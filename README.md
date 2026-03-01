# 🌱 IoT-Based Crop Recommendation System

## 📌 Project Overview

The **IoT Crop Recommendation System** is an intelligent agriculture solution that combines **IoT sensors**, **Machine Learning**, and **Web Technology** to recommend the most suitable crop based on real-time environmental and soil conditions.

The system automatically collects field data using an **ESP32 microcontroller**, integrates live weather information using the **OpenWeather API**, and predicts the best crop using a **Machine Learning model (Random Forest Classifier)** deployed through a **Flask web application**.

This project aims to assist farmers in making data-driven crop selection decisions to improve productivity and reduce agricultural risk.

---

## 🚀 Key Features

✅ Real-time soil and environmental data collection using ESP32
✅ Automatic temperature, humidity, and soil moisture detection
✅ Rainfall data fetched from OpenWeather API
✅ Machine Learning–based crop prediction
✅ Web-based farmer-friendly interface
✅ Top crop recommendation with alternative crops
✅ Automated sensor data integration
✅ Default soil pH handling (sensor optional)

---

## 🧠 Technologies Used

### Hardware

* ESP32 Microcontroller
* Soil Moisture Sensor
* DHT11/DHT22 Temperature & Humidity Sensor

### Software

* Python
* Flask
* Machine Learning (Scikit-learn)
* Random Forest Algorithm
* HTML, CSS, Bootstrap
* Arduino IDE

### APIs

* OpenWeatherMap API (Rainfall Data)

---

## 🏗 System Architecture

```
Sensors (Moisture, Temperature, Humidity)
                ↓
            ESP32 Board
                ↓ (WiFi)
          Flask Web Server
                ↓
      Weather API Integration
                ↓
      Machine Learning Model
                ↓
      Crop Recommendation
                ↓
        Farmer Web Dashboard
```

---

## 📂 Project Structure

```
IoT_Crop_Recommendation_Project/
│
├── ESP32_IoT/
│   └── ESP32_IoT.ino        # ESP32 sensor code
│
├── templates/
│   ├── index.html           # Input dashboard
│   └── result.html          # Prediction result page
│
├── app.py                   # Flask backend application
├── Crop_recommendation.csv  # Training dataset
├── crop_model.pkl           # Trained ML model
├── Smart_IoT_Crop_Recommendation.ipynb
├── requirements.txt         # Python dependencies
└── README.md
```

---

## ⚙️ Machine Learning Model

* Algorithm Used: **Random Forest Classifier**
* Input Parameters:

  * Nitrogen (N)
  * Phosphorus (P)
  * Potassium (K)
  * Temperature
  * Humidity
  * Rainfall
  * Soil Moisture
  * Soil pH *(default value: 6.5)*

The model predicts:

* ✅ Best suited crop
* ✅ Alternative crop suggestions

---

## 🔧 Installation & Setup

### 1️⃣ Clone or Download Project

```bash
git clone <repository-link>
cd IoT_Crop_Recommendation_Project
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Configure Weather API

Open `app.py` and replace:

```python
OPENWEATHER_API_KEY = "YOUR_API_KEY"
```

Get API Key from:
https://openweathermap.org/api

---

### 4️⃣ Upload Code to ESP32

1. Open **Arduino IDE**
2. Connect ESP32
3. Open `ESP32_IoT.ino`
4. Update:

   * WiFi SSID
   * WiFi Password
5. Upload code
6. Note ESP32 IP Address from Serial Monitor

Update in `app.py`:

```python
ESP32_URL = "http://YOUR_ESP32_IP"
```

---

## ▶️ Running the Application

Start Flask server:

```bash
python app.py
```

Open browser:

```
http://localhost:5000
```

---

## 📡 Working Process

1. ESP32 reads sensor values.
2. Flask fetches IoT data through WiFi.
3. Rainfall data is retrieved from Weather API.
4. User enters N, P, K values.
5. ML model predicts suitable crop.
6. Recommended crop displayed on dashboard.

---

## 🧪 Running Without ESP32 (Demo Mode)

If ESP32 is unavailable:

* Flask automatically assigns default sensor values.
* Application continues working for demonstration purposes.

Useful for:

* College demonstrations
* Viva presentations
* Offline testing

---

## 🌾 Output Example

The system displays:

* Input environmental parameters
* Recommended crop
* Reason for recommendation
* Alternative crop options

---

## ⚠️ Notes

* Soil pH sensor is optional.
* Default agricultural pH value **6.5** is used.
* Ensure ESP32 and computer are on the same WiFi network.

---

## 🔮 Future Enhancements

* Live soil pH sensor integration
* Mobile application support
* Cloud deployment
* Automatic irrigation control
* Fertilizer recommendation system
* Farmer language localization

---

## 👨‍💻 Author

**Hari Prasanth S**

🎓 B.Sc Computer Science  
PSG College of Arts and Science  

🎓 BS in Data Science and Applications  
Indian Institute of Technology Madras (Online Degree)

🔗 GitHub: https://github.com/HARIPRASANTH-2005

---

## 📜 License

This project is developed for academic and educational purposes.
