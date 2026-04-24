import cv2
import numpy as np
import os
import uuid
import base64
import threading
from flask import Flask, render_template, request, Response, jsonify

app = Flask(__name__, 
            template_folder=os.path.join(os.path.dirname(__file__), '..', 'templates'),
            static_folder=os.path.join(os.path.dirname(__file__), '..', 'static'))
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), '..', 'uploads')
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

haar_file = os.path.join(os.path.dirname(__file__), '..', 'models', 'haarcascade_frontalface_default.xml')
datasets  = os.path.join(os.path.dirname(__file__), '..', 'datasets')
(width, height) = (130, 100)

# ---------- Preprocessing Pipeline ----------
# CLAHE instance shared across threads (read-only after creation)
_clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))

def preprocess_face(gray_face):
    """
    Multi-stage preprocessing to maximise recognition accuracy:
      1. Bilateral filter  – removes noise while keeping edges sharp
      2. Histogram equalisation – global contrast normalisation
      3. CLAHE             – local contrast enhancement for uneven lighting
      4. Resize to model dimensions
    """
    # 1. Noise removal while preserving edge detail
    denoised = cv2.bilateralFilter(gray_face, d=9, sigmaColor=75, sigmaSpace=75)
    # 2. Global histogram equalisation
    equalised = cv2.equalizeHist(denoised)
    # 3. Adaptive local contrast (CLAHE)
    clahe_img = _clahe.apply(equalised)
    # 4. Standardise size
    resized   = cv2.resize(clahe_img, (width, height))
    return resized

# ---------- Global state ----------
model      = None
names      = {}
model_lock = threading.Lock()
recent_confidences = []

# ---------- Train / Retrain ----------
def train_model():
    global model, names
    print('Training...')
    images_list, labels_list, name_map, id_count = [], [], {}, 0

    for subdir in sorted(os.listdir(datasets)):
        subjectpath = os.path.join(datasets, subdir)
        if not os.path.isdir(subjectpath):
            continue
        name_map[id_count] = subdir
        for filename in os.listdir(subjectpath):
            path = os.path.join(subjectpath, filename)
            img  = cv2.imread(path, 0)
            if img is None:
                continue
            # Resize if needed before preprocessing
            if img.shape != (height, width):
                img = cv2.resize(img, (width, height))
            processed = preprocess_face(img)
            images_list.append(processed)
            labels_list.append(id_count)
        id_count += 1

    if not images_list:
        print('No valid training images found.')
        return

    # LBPH is far more robust than Fisher/Eigen on small, varied datasets.
    # It works on local texture histograms so lighting changes hurt much less.
    new_model = cv2.face.LBPHFaceRecognizer_create(
        radius=1, neighbors=8, grid_x=8, grid_y=8, threshold=200.0
    )
    new_model.train(images_list, np.array(labels_list))

    with model_lock:
        model = new_model
        names = name_map
    print(f'Training complete. {len(images_list)} images, {id_count} people.')

train_model()   # train on startup

face_cascade = cv2.CascadeClassifier(haar_file)
camera = None

def get_camera():
    global camera
    if camera is None or not camera.isOpened():
        camera = cv2.VideoCapture(0)
    return camera

# ---------- Face prediction ----------
# LBPH distance: ~0 = perfect match, >80 = likely unknown
# We use a sigmoid-like mapping for smoother confidence display.
_LBPH_THRESHOLD = 80.0  # distances above this are treated as Unknown

def lbph_distance_to_confidence(distance):
    """Map LBPH chi-square distance to a 0-100% confidence score."""
    if distance >= _LBPH_THRESHOLD:
        return 0.0
    # Exponential decay: conf = 100 * e^(-k*d), tuned so d=0 -> 100%, d=80 -> ~5%
    k = 0.038
    return round(100.0 * (1.0 - distance / _LBPH_THRESHOLD), 1)

def process_face(face_gray, smooth=True):
    # Apply the same preprocessing pipeline used during training
    processed = preprocess_face(face_gray)
    with model_lock:
        if model is None:
            return "Unknown", 0.0
        try:
            label, distance = model.predict(processed)
        except cv2.error:
            return "Unknown", 0.0
        name = names.get(label, "Unknown")

    confidence_pct = lbph_distance_to_confidence(distance)

    if distance < _LBPH_THRESHOLD:
        if smooth:
            recent_confidences.append(confidence_pct)
            if len(recent_confidences) > 7:
                recent_confidences.pop(0)
            return name, sum(recent_confidences) / len(recent_confidences)
        return name, confidence_pct
    else:
        if smooth:
            recent_confidences.clear()
        return "Unknown", 0.0

# ---------- Video stream ----------
def generate_frames():
    cam = get_camera()
    while True:
        success, frame = cam.read()
        if not success:
            break
        gray  = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        upload_cascade = cv2.CascadeClassifier(haar_file)
        faces = upload_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            face_roi   = gray[y:y + h, x:x + w]
            name, conf = process_face(face_roi, smooth=True)
            color = (0, 255, 128) if name != "Unknown" else (0, 80, 255)

            # Rounded box (draw 4 corner brackets instead)
            t = 3   # thickness
            L = 20  # bracket length
            for px, py in [(x,y),(x+w,y),(x,y+h),(x+w,y+h)]:
                dx1 = L if px == x else -L
                dy1 = L if py == y else -L
                cv2.line(frame, (px, py), (px + dx1, py), color, t)
                cv2.line(frame, (px, py), (px, py + dy1), color, t)

            label_text = f"{name}  {conf:.0f}%" if name != "Unknown" else "Unknown"
            (tw, th), _ = cv2.getTextSize(label_text, cv2.FONT_HERSHEY_SIMPLEX, 0.55, 2)
            cv2.rectangle(frame, (x, y - th - 12), (x + tw + 6, y), color, -1)
            cv2.putText(frame, label_text, (x + 3, y - 4),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2)

        ret, buffer = cv2.imencode('.jpg', frame)
        yield (b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')

# =========================================================
# Routes
# =========================================================
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

# ---- Upload & Verify ----
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"})
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"})

    filename  = str(uuid.uuid4()) + ".jpg"
    filepath  = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    img = cv2.imread(filepath)
    if img is None:
        return jsonify({"error": "Invalid image file"})

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    upload_cascade = cv2.CascadeClassifier(haar_file)
    faces = upload_cascade.detectMultiScale(gray, 1.3, 5)

    results = []
    for (x, y, w, h) in faces:
        name, conf = process_face(gray[y:y + h, x:x + w], smooth=False)
        results.append({"name": name, "confidence": round(conf, 1),
                         "box": [int(x), int(y), int(w), int(h)]})

    return jsonify({"faces": results})

# ---- Dataset info ----
@app.route('/dataset_info')
def dataset_info():
    info = []
    for subdir in sorted(os.listdir(datasets)):
        path = os.path.join(datasets, subdir)
        if not os.path.isdir(path):
            continue
        count = sum(1 for f in os.listdir(path)
                    if cv2.imread(os.path.join(path, f), 0) is not None)
        info.append({"name": subdir, "images": count})
    return jsonify({"people": info})

# ---- Retrain ----
@app.route('/retrain', methods=['POST'])
def retrain():
    t = threading.Thread(target=train_model)
    t.start()
    t.join()
    return jsonify({"status": "ok", "people": len(names)})

# ---- Add new person (save uploaded face crops to dataset) ----
@app.route('/add_person', methods=['POST'])
def add_person():
    person_name = request.form.get('name', '').strip()
    if not person_name:
        return jsonify({"error": "Name is required"})

    files = request.files.getlist('photos')
    if not files:
        return jsonify({"error": "No photos uploaded"})

    person_dir = os.path.join(datasets, person_name)
    os.makedirs(person_dir, exist_ok=True)

    upload_cascade = cv2.CascadeClassifier(haar_file)
    saved = 0
    next_id = len(os.listdir(person_dir)) + 1

    for file in files:
        img = cv2.imdecode(np.frombuffer(file.read(), np.uint8), cv2.IMREAD_COLOR)
        if img is None:
            continue
        gray  = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = upload_cascade.detectMultiScale(gray, 1.3, 4)
        for (x, y, w, h) in faces:
            face  = gray[y:y+h, x:x+w]
            resized = cv2.resize(face, (width, height))
            cv2.imwrite(os.path.join(person_dir, f"{next_id}.png"), resized)
            next_id += 1
            saved += 1

    if saved == 0:
        return jsonify({"error": "No faces detected in the uploaded photos"})

    return jsonify({"status": "ok", "saved": saved, "name": person_name,
                    "message": f"Saved {saved} face crop(s). Click Retrain to update the model."})

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False, port=5050)
