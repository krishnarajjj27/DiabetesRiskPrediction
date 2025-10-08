from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

app = Flask(__name__)

# Define feature order (same as in diabetes.csv)
FEATURE_ORDER = [
    "Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
    "Insulin", "BMI", "DiabetesPedigreeFunction", "Age"
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        if request.is_json or request.content_type == 'application/json':
            # Input from AJAX (JSON)
            data = request.get_json()
            features = [float(data[feature]) for feature in FEATURE_ORDER]
        else:
            # Input from form (HTML) - fallback for direct form submission
            features = [float(request.form[feature]) for feature in FEATURE_ORDER]

        # Convert to numpy array
        final_features = np.array(features).reshape(1, -1)

        # Get prediction probability
        prob = model.predict_proba(final_features)[0][1]
        
        if prob >= 0.5:
            prediction_text = "High likelihood of disease detected."
        else:
            prediction_text = "No significant indication of disease detected."

        probability_text = f"Confidence Level: {prob*100:.2f}%"

        # Always return JSON for consistency with AJAX calls
        return jsonify({
            "prediction": prediction_text, 
            "confidence": probability_text,
            "probability": float(prob)
        })

    except Exception as e:
        return jsonify({
            "prediction": "An error occurred while processing your request.",
            "confidence": "Please check your input values and try again.",
            "error": str(e)
        }), 400

if __name__ == "__main__":
    app.run(debug=True)