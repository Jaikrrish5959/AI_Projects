# 09 — Plant Disease Detection

CNN-based classifier that identifies diseases in plant leaves across 25 categories (Apple, Corn, Grape, Potato, Tomato).

## What It Does

- **Train** — Trains a deep CNN on labeled leaf images (25 disease/healthy classes)
- **Predict** — Classifies a leaf image and outputs the disease name
- **GUI** — Tkinter-based GUI for browsing and classifying leaf images

### Supported Classes

| Plant | Diseases |
|-------|----------|
| 🍎 Apple | Apple Scab, Black Rot, Cedar Apple Rust, Healthy |
| 🌽 Corn | Cercospora Leaf Spot, Common Rust, Northern Leaf Blight, Healthy |
| 🍇 Grape | Black Rot, Esca (Black Measles), Leaf Blight, Healthy |
| 🥔 Potato | Early Blight, Late Blight, Healthy |
| 🍅 Tomato | Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot, Spider Mites, Target Spot, Yellow Leaf Curl Virus, Mosaic Virus, Healthy |

## Tech Stack

- **Keras / TensorFlow** — CNN model (5 Conv2D + BatchNorm + MaxPool layers)
- **Tkinter** — Desktop GUI for predictions
- **ImageDataGenerator** — Data augmentation during training

## Project Structure

```
09-plant-disease-detection/
├── src/
│   ├── train.py                # Train the CNN model
│   ├── predict.py              # Command-line prediction
│   └── predict_gui.py          # Tkinter GUI for prediction
├── models/                     # Saved model (model.json + model.weights.h5)
├── dataset/
│   ├── train/                  # Training images (organized by class)
│   └── test/                   # Test images
└── test_images/                # Individual test images for quick testing
```

## How to Run

```bash
pip install tensorflow keras numpy pillow

# Train the model
python src/train.py

# Predict from command line
python src/predict.py

# Use the GUI
python src/predict_gui.py
```
