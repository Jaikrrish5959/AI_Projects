# 13 — Heart Disease Prediction

Predict heart disease using Gaussian Naive Bayes on clinical patient data.

## What It Does

- Loads the UCI Heart Disease dataset (`hearts.csv`)
- Encodes categorical features (Sex, ChestPainType, RestingECG, etc.)
- Splits data 80/20 and trains a Gaussian Naive Bayes classifier
- Evaluates with accuracy, precision, recall, F1 score, and confusion matrix
- Makes predictions on custom patient data

## Tech Stack

- **scikit-learn** — Gaussian Naive Bayes, metrics, preprocessing
- **pandas / NumPy** — Data manipulation

## Project Structure

```
13-heart-disease-prediction/
├── src/
│   └── model.py                # Training, evaluation, and prediction
└── data/
    └── hearts.csv              # UCI Heart Disease dataset (918 records)
```

## How to Run

```bash
pip install scikit-learn pandas numpy
python src/model.py
```

### Dataset Features

| Feature | Description |
|---------|-------------|
| Age | Patient age |
| Sex | M/F |
| ChestPainType | TA, ATA, NAP, ASY |
| RestingBP | Resting blood pressure |
| Cholesterol | Serum cholesterol |
| FastingBS | Fasting blood sugar > 120 mg/dl |
| RestingECG | Normal, ST, LVH |
| MaxHR | Maximum heart rate achieved |
| ExerciseAngina | Y/N |
| Oldpeak | ST depression |
| ST_Slope | Up, Flat, Down |
