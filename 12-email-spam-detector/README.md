# 12 — Email Spam Detector

NLP-based email spam classifier with a Flask web interface. Uses Multinomial Naive Bayes on bag-of-words features.

## What It Does

- **Train** — Preprocesses emails (stemming, stopword removal), vectorizes with CountVectorizer, trains a Naive Bayes classifier
- **Web App** — Flask interface where users can paste an email and get a Spam/Ham prediction
- **Persistence** — Trained model and vectorizer are saved as `.pkl` files for reuse

## Tech Stack

- **scikit-learn** — Multinomial Naive Bayes, CountVectorizer
- **NLTK** — Text preprocessing (stemming, stopwords)
- **Flask** — Web server
- **pandas / seaborn** — Data loading and visualization

## Project Structure

```
12-email-spam-detector/
├── src/
│   ├── train.py                # Train the spam classifier
│   └── app.py                  # Flask web application
├── models/
│   ├── model.pkl               # Trained Naive Bayes model
│   └── cv-transform.pkl        # Fitted CountVectorizer
├── data/
│   └── EmailCollection.csv     # Training dataset
├── static/                     # CSS, images, GIFs
└── templates/
    ├── home.html               # Input form
    └── result.html             # Prediction result
```

## How to Run

```bash
pip install flask scikit-learn nltk pandas seaborn matplotlib

# Train the model (generates model.pkl and cv-transform.pkl)
python src/train.py

# Start the web app
python src/app.py
```

Then open `http://localhost:5000` in your browser.
