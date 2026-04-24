# 02 — Face Recognition

A Flask-based web application for face recognition with dataset creation, augmentation, and live verification.

## What It Does

- **Create datasets** — Capture face images from webcam to build a training set
- **Process & augment** — Preprocess and augment datasets for better model accuracy
- **Recognize faces** — Identify known faces via webcam in real time
- **Web interface** — Modern glassmorphic UI to upload images and verify against the dataset

## Tech Stack

- **OpenCV** — Face detection (Haar cascades), image processing
- **Flask** — Web server and API
- **HTML/CSS/JS** — Frontend with glassmorphic design

## Project Structure

```
02-face-recognition/
├── src/
│   ├── app.py                  # Flask web application
│   ├── create_data.py          # Capture face images from webcam
│   ├── face_recognize.py       # Face recognition logic
│   ├── process_datasets.py     # Dataset preprocessing
│   └── augment_datasets.py     # Data augmentation
├── models/
│   └── haarcascade_frontalface_default.xml
├── static/                     # CSS, JS assets
├── templates/                  # HTML templates
├── uploads/                    # Uploaded images for verification
└── datasets/                   # Training face datasets
```

## How to Run

```bash
pip install opencv-python flask numpy pillow
python src/app.py
```

Then open `http://localhost:5000` in your browser.
