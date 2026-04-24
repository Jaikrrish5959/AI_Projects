# 04 — Object Tracking by Color

Track objects in real-time based on their HSV color signature, with directional output (Left/Right/Front/Stop).

## What It Does

- Captures live video and applies Gaussian blur + HSV conversion
- Creates a binary mask for a target color range
- Finds contours and tracks the largest color blob
- Outputs directional commands based on object position and size:
  - **Left** / **Right** — Object is off-center
  - **Front** — Object is small (far away)
  - **Stop** — Object is close (large radius)
- Includes an **HSV calibration tool** for tuning color thresholds

## Tech Stack

- **OpenCV** — Image processing, contour detection
- **imutils** — Frame resizing

## Project Structure

```
04-object-tracking-by-color/
└── src/
    ├── main.py                 # Main tracking script
    ├── color_calibration.py    # HSV color range calibration tool
    └── combined_tracker.py     # Multi-object combined tracker
```

## How to Run

```bash
pip install opencv-python imutils numpy
# Calibrate HSV thresholds first
python src/color_calibration.py
# Then run the tracker
python src/main.py
```
