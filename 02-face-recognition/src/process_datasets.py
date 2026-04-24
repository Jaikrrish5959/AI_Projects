import cv2
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
haar_file = os.path.join(BASE_DIR, 'models', 'haarcascade_frontalface_default.xml')
datasets = os.path.join(BASE_DIR, 'datasets')
(width, height) = (130, 100)

face_cascade = cv2.CascadeClassifier(haar_file)

print('Standardizing raw dataset images...')
processed_count = 0
deleted_count = 0

for (subdirs, dirs, files) in os.walk(datasets):
    for subdir in dirs:
        subjectpath = os.path.join(datasets, subdir)
        for filename in os.listdir(subjectpath):
            path = os.path.join(subjectpath, filename)
            
            img = cv2.imread(path)
            if img is None:
                continue
                
            # OpenCV shape is (Height, Width). If it's exactly 100x130, it is already processed.
            if img.shape[0] == height and img.shape[1] == width:
                continue

            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            # detect faces
            faces = face_cascade.detectMultiScale(gray, 1.3, 4)
            
            if len(faces) > 0:
                # Take the first detected face
                (x, y, w, h) = faces[0]
                face = gray[y:y + h, x:x + w]
                face_resize = cv2.resize(face, (width, height))
                # overwrite with cropped gray face
                cv2.imwrite(path, face_resize)
                processed_count += 1
                print(f"Cropped and Resized: {path}")
            else:
                # If we cannot find a face, we must delete it or it will crash the trainer!
                print(f"No face detected in {path}, deleting to protect training...")
                os.remove(path)
                deleted_count += 1

print(f"Done! Processed {processed_count} images. Skipped/Deleted {deleted_count} invalid images.")
