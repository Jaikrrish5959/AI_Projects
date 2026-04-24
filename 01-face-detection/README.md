# 01 — Face Detection

Real-time face detection from webcam feed using OpenCV's Haar Cascade classifier.

## What It Does

- Captures live video from a webcam
- Converts each frame to grayscale
- Detects faces using the pre-trained `haarcascade_frontalface_default.xml` classifier
- Draws green bounding boxes around detected faces
- Press **Esc** to exit

## Tech Stack

- **OpenCV** — Video capture, image processing, Haar cascade detection

## Project Structure

```
01-face-detection/
├── src/
│   └── face_detect.py          # Main detection script
└── models/
    └── haarcascade_frontalface_default.xml
```

## How to Run

```bash
pip install opencv-python
python src/face_detect.py
```

> **Note:** Adjust `cv2.VideoCapture(1)` to `cv2.VideoCapture(0)` if you only have one camera.
