# 05 — Object Recognition (MobileNet SSD)

Real-time multi-class object detection using a pre-trained MobileNet SSD deep learning model.

## What It Does

- Loads a pre-trained MobileNet SSD model (Caffe format)
- Captures live video from webcam
- Detects 20 object classes: person, car, cat, dog, bicycle, aeroplane, bus, and more
- Draws labeled bounding boxes with confidence scores
- Press **Esc** to exit

## Tech Stack

- **OpenCV DNN** — Deep neural network inference
- **MobileNet SSD** — Pre-trained Caffe model for object detection
- **imutils** — Frame resizing

## Project Structure

```
05-object-recognition-mobilenet/
├── src/
│   └── detect.py               # Main detection script
└── models/
    ├── MobileNetSSD_deploy.caffemodel       # Pre-trained weights
    └── MobileNetSSD_deploy.prototxt.txt     # Network architecture
```

## How to Run

```bash
pip install opencv-python imutils numpy
python src/detect.py
```

> **Note:** The confidence threshold is set to `0.2` (20%). Increase it for fewer false positives.
