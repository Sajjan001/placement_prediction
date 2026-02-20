# ML Placement Prediction 🎯

A machine learning web application that predicts student placement probability based on academic and extracurricular factors.

## Features

- 🎨 Modern, responsive UI with gradient design
- 🤖 Machine learning model for placement prediction
- 📊 Real-time prediction results
- 🚀 Production-ready deployment configuration

## Requirements

- Python 3.9+
- See `requirements.txt` for dependencies

## Installation & Local Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Sajjan001/placement_prediction.git
   cd placement_prediction
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   
   # On Windows
   .\venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python app.py
   ```

5. **Open in browser:**
   ```
   http://localhost:5000
   ```

## Deployment on Render

### Prerequisites
- Push code to GitHub
- Render account (render.com)

### Steps

1. **Push to GitHub:**
   ```bash
   git push -u origin main
   ```

2. **Deploy on Render:**
   - Go to [render.com](https://render.com)
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Render will auto-detect and deploy!

3. **Build Settings:**
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`

## Project Structure

```
placement_prediction/
├── app.py                  # Flask application
├── Place_model.pkl        # Pre-trained ML model
├── requirements.txt       # Python dependencies
├── Procfile              # Deployment configuration
├── render.yaml           # Render-specific config
├── README.md             # This file
└── templates/
    └── index.html        # Web interface
```

## Model Details

The model uses the following student parameters for prediction:
- **CGPA** - Cumulative Grade Point Average (0.0 - 10.0)
- **Aptitude** - Aptitude test score (0 - 100)
- **Communication** - Communication skills score (0 - 100)
- **Internship** - Number of internships (0+)
- **Projects** - Number of projects (0+)

## Technologies Used

- **Backend:** Flask
- **ML:** scikit-learn
- **Frontend:** HTML5, CSS3
- **Deployment:** Gunicorn, Render

## Live Demo

[Render Live Link](https://placement-prediction-blah.onrender.com) (Replace with your Render URL after deployment)

## Troubleshooting

### Model not found error
- Ensure `Place_model.pkl` is in the root directory
- For Render: Make sure the model file is committed to Git

### Port error
- The app automatically uses PORT from environment variables or defaults to 5000

### Import errors
- Run `pip install -r requirements.txt` to ensure all dependencies are installed

## Future Improvements

- Add confidence scores to predictions
- Improve model accuracy with more training data
- Add visualization of prediction metrics
- Implement API endpoint for programmatic access

## License

This project is open source and available under the MIT License.

## Author

Your Name / Sajjan001

## Support

For issues and questions, please open an issue on GitHub.