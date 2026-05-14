from flask import Flask, render_template, request
import joblib
from feature_extraction import extract_features

app = Flask(__name__)

# Load trained model
model = joblib.load("model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    url = request.form["url"]

    # Extract features
    features = extract_features(url)

    # Model prediction
    prediction = model.predict([features])[0]
    # Strong phishing indicators
    short_url = features[2]
    symbol_at = features[3]
    using_ip = features[0]
    # Override for highly suspicious URLs
    
    if short_url == 1 or symbol_at == 1 or using_ip == 1:
        prediction = 1

    # Confidence score
    probability = model.predict_proba([features])[0]

    confidence = round(max(probability) * 100, 2)

    if prediction == 1:
        result = "Phishing Website"
        color = "red"
    else:
        result = "Legitimate Website"
        color = "green"

    return render_template(
        "index.html",
        result=result,
        confidence=confidence,
        color=color,
        url=url
    )


if __name__ == "__main__":
    app.run(debug=True)