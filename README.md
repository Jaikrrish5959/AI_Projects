# 🤖 AI & Machine Learning Projects

A curated collection of AI/ML projects spanning Computer Vision, Natural Language Processing, Classical Machine Learning, and Reinforcement Learning.

---

## 📂 Projects

### Computer Vision

| # | Project | Description | Stack |
|---|---------|-------------|-------|
| 01 | [Face Detection](./01-face-detection/) | Real-time face detection using Haar cascades | OpenCV |
| 02 | [Face Recognition](./02-face-recognition/) | Face recognition web app with dataset management | OpenCV, Flask |
| 03 | [Emotion Recognition](./03-emotion-recognition/) | Real-time facial emotion detection from webcam | OpenCV, facial_emotion_recognition |
| 04 | [Object Tracking by Color](./04-object-tracking-by-color/) | HSV color-based object tracking with direction control | OpenCV, imutils |
| 05 | [Object Recognition (MobileNet)](./05-object-recognition-mobilenet/) | Real-time object detection using MobileNet SSD | OpenCV DNN, Caffe |
| 06 | [Car Detection & Traffic](./06-car-detection-traffic/) | Vehicle detection with traffic density estimation | OpenCV, Haar cascades |
| 07 | [License Plate Reader](./07-license-plate-reader/) | Automatic number plate recognition via contour detection + OCR | OpenCV, Tesseract |
| 08 | [OCR Text Extraction](./08-ocr-text-extraction/) | Extract text from images using Tesseract OCR | Pillow, Tesseract |
| 09 | [Plant Disease Detection](./09-plant-disease-detection/) | CNN-based leaf disease classifier (25 classes) | Keras, TensorFlow |
| 10 | [Image Classification](./10-image-classification/) | Binary image classifier (Thanos vs Joker) | Keras, TensorFlow |

### Natural Language Processing

| # | Project | Description | Stack |
|---|---------|-------------|-------|
| 12 | [Email Spam Detector](./12-email-spam-detector/) | Spam/Ham classifier with Flask web interface | scikit-learn, NLTK, Flask |

### Classical Machine Learning

| # | Project | Description | Stack |
|---|---------|-------------|-------|
| 11 | [Traffic Sign Recognition](./11-traffic-sign-recognition/) | Road sign classifier with PyQt5 GUI (43 classes) | Keras, PyQt5 |
| 13 | [Heart Disease Prediction](./13-heart-disease-prediction/) | Heart disease predictor using Naive Bayes | scikit-learn, pandas |
| 14 | [Titanic Survival Prediction](./14-titanic-survival-prediction/) | Titanic passenger survival predictor with EDA | scikit-learn, pandas, seaborn |

### Reinforcement Learning & Games

| # | Project | Description | Stack |
|---|---------|-------------|-------|
| 15 | [AI Snake Game](./15-ai-snake-game/) | Snake game with Hamilton/Greedy AI solvers | Python, pygame |

---

## 🛠️ General Setup

Most projects require Python 3.7+ and the following common dependencies:

```bash
pip install opencv-python numpy pandas scikit-learn matplotlib seaborn
pip install tensorflow keras flask pillow imutils
pip install pytesseract nltk
```

> **Note:** Some projects require [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) to be installed on your system.

Refer to each project's README for specific instructions.

---

## 📁 Repository Structure

```
code/
├── 01-face-detection/
├── 02-face-recognition/
├── 03-emotion-recognition/
├── 04-object-tracking-by-color/
├── 05-object-recognition-mobilenet/
├── 06-car-detection-traffic/
├── 07-license-plate-reader/
├── 08-ocr-text-extraction/
├── 09-plant-disease-detection/
├── 10-image-classification/
├── 11-traffic-sign-recognition/
├── 12-email-spam-detector/
├── 13-heart-disease-prediction/
├── 14-titanic-survival-prediction/
├── 15-ai-snake-game/
└── _archive/                  ← Original ZIP backups
```
