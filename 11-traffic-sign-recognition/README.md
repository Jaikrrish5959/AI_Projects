# 11 — Traffic Sign Recognition

CNN-based traffic sign classifier with a PyQt5 desktop GUI. Recognizes 43 classes of German traffic signs.

## What It Does

- **Train** — Trains a deep CNN on the German Traffic Sign Recognition Benchmark (GTSRB)
- **Classify** — Browse an image and classify it via the GUI
- **GUI** — PyQt5 interface with image preview, training controls, and result display

### Sample Classes

Speed limits, No passing, Yield, Stop, No entry, Dangerous curves, Road work, Traffic signals, Pedestrians, and more (43 total).

## Tech Stack

- **Keras / TensorFlow** — Deep CNN with dropout regularization
- **PyQt5** — Desktop GUI
- **Pillow** — Image loading and resizing
- **Matplotlib** — Training accuracy/loss visualization

## Project Structure

```
11-traffic-sign-recognition/
├── src/
│   └── main.py                 # GUI app with training + classification
├── models/
│   └── my_model.h5             # Pre-trained model weights
└── dataset/
    └── train/                  # GTSRB training images (43 class folders)
```

## How to Run

```bash
pip install tensorflow keras numpy pillow matplotlib PyQt5 scikit-learn
python src/main.py
```

1. Click **"Training"** to retrain the model (or use the pre-trained `my_model.h5`)
2. Click **"Browse Image"** to select a traffic sign image
3. Click **"Classify"** to identify the sign
