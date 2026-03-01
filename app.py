from flask import Flask, render_template, request, jsonify
import requests
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import numpy as np

app = Flask(__name__)

ESP32_URL = "http://YOUR_ESP32_IP"
OPENWEATHER_API_KEY = "YOUR_API_KEY"
CITY = "Pollachi"
COUNTRY = "IN"

# Load or train the model
df = pd.read_csv("Crop_recommendation.csv")
X = df[['N','P','K','temperature','humidity','ph','rainfall','moisture']]
y = df['label']
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)
joblib.dump(model, "crop_model.pkl")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/sensor-data")
def sensor_data():
    try:
        esp32_data = requests.get(ESP32_URL).json()
    except:
        esp32_data = {"temperature": 0, "humidity": 0, "moisture": 0}

    try:
        weather_url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY},{COUNTRY}&appid={OPENWEATHER_API_KEY}&units=metric"
        weather_data = requests.get(weather_url).json()
        rainfall = weather_data.get("rain", {}).get("1h", 0)
    except:
        rainfall = 0

    sensor_data = {
        "temperature": esp32_data.get("temperature", 0),
        "humidity": esp32_data.get("humidity", 0),
        "moisture": esp32_data.get("moisture", 0),
        "rainfall": rainfall
    }
    return jsonify(sensor_data)

def parse_value(val):
    # Remove anything that's not a number or dot
    return float(''.join(c for c in val if c.isdigit() or c == '.'))

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Collect form data
        N = float(request.form["N"])
        P = float(request.form["P"])
        K = float(request.form["K"])
        temperature = parse_value(request.form["temperature"])
        humidity = parse_value(request.form["humidity"])
        rainfall = parse_value(request.form["rainfall"])
        moisture = parse_value(request.form["moisture"])

        # Use a default pH value (as per your chosen Option 1)
        ph = 6.5

        # Prepare data for prediction
        features = np.array([[N, P, K, temperature, humidity, ph, rainfall, moisture]])
        probabilities = model.predict_proba(features)[0]
        top_indices = np.argsort(probabilities)[::-1][:3]
        top_crops = [model.classes_[i] for i in top_indices]
        recommended_crop = top_crops[0]
        alternatives = top_crops[1:]

        reason = (
            f"The recommended crop '{recommended_crop}' is best suited for your "
            f"current soil and weather conditions based on the model analysis."
        )

        return render_template(
            "result.html",
            nitrogen=N,
            phosphorus=P,
            potassium=K,
            temperature=temperature,
            humidity=humidity,
            moisture=moisture,
            rainfall=rainfall,
            recommended_crop=recommended_crop,
            reason=reason,
            alternatives=alternatives
        )

    except Exception as e:
        return str(e)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
