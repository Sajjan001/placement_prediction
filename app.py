from flask import Flask, render_template, request
import pickle
import numpy as np
import os

app = Flask(__name__)

# Load model (handle both local and production paths)
model_path = 'Place_model.pkl'
if os.path.exists(model_path):
    model = pickle.load(open(model_path, 'rb'))
else:
    raise FileNotFoundError(f"Model file not found: {model_path}")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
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
    except Exception as e:
        return render_template('index.html', prediction_text=f"Error: {str(e)}")

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)