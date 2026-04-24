# 14 — Titanic Survival Prediction

Predict Titanic passenger survival using Gaussian Naive Bayes with full Exploratory Data Analysis.

## What It Does

- **EDA** (`eda.py`) — Comprehensive analysis with:
  - Missing data visualization (missingno)
  - Survival count plots
  - Gender & class survival breakdowns
  - Correlation matrix
- **Model** (`model.py`) — Trains a Gaussian Naive Bayes classifier to predict survival
- Handles missing values (Age → mean, Embarked → mode)
- Label encodes categorical features (Sex, Embarked)

## Tech Stack

- **scikit-learn** — Gaussian Naive Bayes, LabelEncoder
- **pandas / NumPy** — Data manipulation
- **matplotlib / seaborn / missingno** — Visualization

## Project Structure

```
14-titanic-survival-prediction/
├── src/
│   ├── model.py                # Train and evaluate the classifier
│   └── eda.py                  # Exploratory Data Analysis
├── models/
│   └── model.pkl               # Saved trained model
└── data/
    └── titanic.csv             # Titanic passenger dataset (891 records)
```

## How to Run

```bash
pip install scikit-learn pandas numpy matplotlib seaborn missingno

# Run EDA (generates visualizations)
python src/eda.py

# Train and evaluate the model
python src/model.py
```
