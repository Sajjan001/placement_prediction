from flask import Flask, render_template, request
import pickle
import numpy as np


app = Flask(__name__)

model = pickle.load(open('Place_model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    cgpa = float(request.form['cgpa'])
    aptitude = float(request.form['aptitude'])
    communication = float(request.form['communication'])
    internship = float(request.form['internship'])
    projects = float(request.form['projects'])
    
    features = np.array([[cgpa, aptitude, communication, internship, projects]])
    prediction = model.predict(features)
    
    if prediction[0] == 1:
        result = "Congratulations! You are likely to be placed."
    else:
        result = "Unfortunately, you may not be placed. Keep improving your skills!"
        
    return render_template('index.html', prediction_text=result)

if __name__ == '__main__':
    app.run(debug=False)