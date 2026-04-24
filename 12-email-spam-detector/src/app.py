# Importing essential libraries
from flask import Flask, render_template, request
import pickle
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load the Multinomial Naive Bayes model and CountVectorizer object from disk
filename = os.path.join(BASE_DIR, 'models', 'model.pkl')
classifier = pickle.load(open(filename, 'rb'))
cv = pickle.load(open(os.path.join(BASE_DIR, 'models', 'cv-transform.pkl'),'rb'))
app = Flask(__name__,
            template_folder=os.path.join(BASE_DIR, 'templates'),
            static_folder=os.path.join(BASE_DIR, 'static'))

@app.route('/')
def home():
	return render_template('home.html')

@app.route('/predict',methods=['POST'])
def predict():
    if request.method == 'POST':
    	message = request.form['message']
    	data = [message]
    	vect = cv.transform(data).toarray()
    	my_prediction = classifier.predict(vect)
    	return render_template('result.html', prediction=my_prediction)

if __name__ == '__main__':
	app.run(port=5051)
