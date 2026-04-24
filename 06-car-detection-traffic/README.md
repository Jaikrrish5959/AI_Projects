# 06 — Car Detection & Traffic Estimation

Detect vehicles in a webcam feed using Haar cascades and estimate traffic density.

## What It Does

- Captures live video from webcam
- Detects cars using a Haar cascade classifier (`cars.xml`)
- Draws green bounding boxes around detected vehicles
- Estimates traffic density:
  - **≥ 8 vehicles** → "More Traffic, Please on the RED Signal"
  - **< 8 vehicles** → "No traffic"
- Press **Esc** to exit

## Tech Stack

- **OpenCV** — Haar cascade-based vehicle detection
- **imutils** — Frame resizing

## Project Structure

```
06-car-detection-traffic/
└── src/
    └── car_detect.py           # Main detection script
```

## How to Run

```bash
pip install opencv-python imutils
python src/car_detect.py
```

> **Note:** This script requires a `cars.xml` Haar cascade file in the working directory. You can find pre-trained car cascade classifiers online.
