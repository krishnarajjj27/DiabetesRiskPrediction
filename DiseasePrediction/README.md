# Disease Prediction System

A professional AI-powered diabetes risk assessment web application built with Flask and machine learning. This system uses a Random Forest classifier to predict diabetes risk based on medical indicators with a modern, responsive web interface.

## 🚀 Features

- **AI-Powered Predictions**: Uses a Random Forest classifier trained on medical data
- **Professional Web Interface**: Modern, responsive design with medical-grade UI
- **Real-time Assessment**: Instant diabetes risk evaluation
- **REST API**: JSON-based API for integration with other systems
- **Confidence Scoring**: Provides probability scores for predictions
- **Error Handling**: Robust input validation and error management

## 📊 Dataset

The model is trained on the **Pima Indians Diabetes Database** containing:
- **768 samples** of medical data
- **8 medical features** for prediction
- Binary classification (diabetes/no diabetes)

### Input Features

1. **Pregnancies**: Number of times pregnant
2. **Glucose**: Plasma glucose concentration (mg/dL)
3. **BloodPressure**: Diastolic blood pressure (mm Hg)
4. **SkinThickness**: Triceps skin fold thickness (mm)
5. **Insulin**: 2-Hour serum insulin (mu U/ml)
6. **BMI**: Body mass index (weight in kg/(height in m)²)
7. **DiabetesPedigreeFunction**: Diabetes pedigree function
8. **Age**: Age in years

## 🛠️ Technology Stack

- **Backend**: Flask (Python web framework)
- **Machine Learning**: scikit-learn (Random Forest Classifier)
- **Frontend**: HTML5, CSS3, JavaScript (AJAX)
- **Data Processing**: pandas, numpy
- **Model Persistence**: pickle

## 📁 Project Structure

```
DiseasePrediction/
├── app.py                 # Flask web application
├── train_model.py         # Model training script
├── test_api.py           # API testing script
├── model.pkl             # Trained model (generated)
├── diabetes.csv          # Training dataset
├── static/
│   ├── css/
│   │   ├── style.css     # Main stylesheet
│   │   └── BG.jpg        # Background image
│   └── js/               # JavaScript files
├── templates/
│   └── index.html        # Main web interface
└── README.md             # Project documentation
```

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- pip (Python package manager)

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd DiseasePrediction
   ```

2. **Install dependencies**:
   ```bash
   pip install flask scikit-learn pandas numpy pickle-mixin requests
   ```

3. **Train the model**:
   ```bash
   python train_model.py
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Access the application**:
   Open your browser and navigate to `http://127.0.0.1:5000`

## 🔬 Model Performance

The Random Forest classifier is trained with:
- **Class balancing** to handle imbalanced dataset
- **Train-test split**: 80% training, 20% testing
- **Random state**: 42 for reproducible results

## 🌐 API Usage

### Web Interface
Access the user-friendly web interface at `http://127.0.0.1:5000`

### REST API Endpoint

**POST** `/predict`

**Request Body** (JSON):
```json
{
    "Pregnancies": 2,
    "Glucose": 120,
    "BloodPressure": 70,
    "SkinThickness": 20,
    "Insulin": 79,
    "BMI": 25.3,
    "DiabetesPedigreeFunction": 0.5,
    "Age": 33
}
```

**Response** (JSON):
```json
{
    "prediction": "No significant indication of disease detected.",
    "confidence": "Confidence Level: 25.67%",
    "probability": 0.2567
}
```

### Testing the API

Use the provided test script:
```bash
python test_api.py
```

## 🎨 User Interface

The web application features:
- **Professional medical design** with clean, modern aesthetics
- **Responsive layout** that works on desktop and mobile devices
- **Real-time form validation** and user feedback
- **Interactive results display** with confidence scores
- **Accessibility features** for better usability

## 🔧 Configuration

### Model Parameters
- **Algorithm**: Random Forest Classifier
- **Class Weight**: Balanced (handles class imbalance)
- **Random State**: 42 (for reproducibility)

### Flask Configuration
- **Debug Mode**: Enabled for development
- **Host**: 127.0.0.1 (localhost)
- **Port**: 5000

## 📈 Usage Examples

### Example 1: Low Risk Patient
```python
data = {
    "Pregnancies": 1,
    "Glucose": 85,
    "BloodPressure": 66,
    "SkinThickness": 29,
    "Insulin": 0,
    "BMI": 26.6,
    "DiabetesPedigreeFunction": 0.351,
    "Age": 31
}
# Expected: Low risk
```

### Example 2: High Risk Patient
```python
data = {
    "Pregnancies": 6,
    "Glucose": 148,
    "BloodPressure": 72,
    "SkinThickness": 35,
    "Insulin": 0,
    "BMI": 33.6,
    "DiabetesPedigreeFunction": 0.627,
    "Age": 50
}
# Expected: High risk
```

## 🛡️ Error Handling

The application includes comprehensive error handling:
- **Input validation** for all medical parameters
- **Type checking** for numerical inputs
- **Range validation** for medical values
- **Graceful error responses** with user-friendly messages

## 🔄 Development Workflow

1. **Model Development**: Train and evaluate models in `train_model.py`
2. **API Development**: Develop Flask endpoints in `app.py`
3. **Frontend Development**: Create UI in `templates/` and `static/`
4. **Testing**: Use `test_api.py` for API testing
5. **Deployment**: Deploy using Flask's built-in server or production WSGI

## 📝 Medical Disclaimer

⚠️ **Important**: This application is for educational and demonstration purposes only. It should not be used for actual medical diagnosis or treatment decisions. Always consult with qualified healthcare professionals for medical advice.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

Created as part of a machine learning and web development portfolio project.

## 🔗 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [scikit-learn Documentation](https://scikit-learn.org/)
- [Pima Indians Diabetes Database](https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database)

---

