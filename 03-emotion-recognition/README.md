# 03 — Emotion Recognition

Real-time facial emotion detection from webcam using a pre-trained emotion recognition model.

## What It Does

- Captures live video from webcam
- Detects faces and classifies emotions (happy, sad, angry, surprise, etc.)
- Overlays emotion labels on the video feed
- Press **Esc** to exit

## Tech Stack

- **OpenCV** — Video capture and display
- **facial_emotion_recognition** — Pre-trained emotion classifier

## Project Structure

```
03-emotion-recognition/
└── src/
    └── emotion_detect.py       # Main emotion detection script
```

## How to Run

```bash
pip install opencv-python facial_emotion_recognition
python src/emotion_detect.py
```

> **Note:** The model runs on CPU by default. Change `device='cpu'` to `device='gpu'` for GPU acceleration.
