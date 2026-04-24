# 10 — Image Classification (Thanos vs Joker)

Binary CNN classifier that distinguishes between Thanos and Joker images.

## What It Does

- **Train** — Trains a CNN on labeled images of Thanos and Joker
- **Test** — Classifies images from a test directory
- **Download** — Utility script to download training images from Google

## Tech Stack

- **Keras / TensorFlow** — CNN model (Conv2D → MaxPool → Dense)
- **ImageDataGenerator** — Data augmentation and rescaling
- **pygoogle_image** — Dataset download utility

## Project Structure

```
10-image-classification/
├── src/
│   ├── train.py                # Train the CNN model
│   ├── test.py                 # Run predictions on test images
│   └── download_dataset.py     # Download images from Google
├── models/
│   ├── model.json              # Saved model architecture
│   └── model.weights.h5        # Saved model weights
└── dataset/
    ├── train/
    │   ├── joker/
    │   └── thanos/
    └── val/
        ├── joker/
        └── thanos/
```

## How to Run

```bash
pip install tensorflow keras numpy pillow

# Train the model
python src/train.py

# Test predictions
python src/test.py
```

> **Note:** Update the test image path in `test.py` to match your local directory.
