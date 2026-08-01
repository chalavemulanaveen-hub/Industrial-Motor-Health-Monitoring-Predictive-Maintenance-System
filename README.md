# 🏭 Industrial Motor Health Monitoring & Predictive Maintenance System

An AI-powered web application developed using **Python, Flask, SQLite, and Machine Learning** to monitor industrial motor parameters and predict motor health for preventive maintenance.

---

## 📖 Overview

The **Industrial Motor Health Monitoring & Predictive Maintenance System** is designed to simulate real-time monitoring of industrial motors. It analyzes important operating parameters and uses a Machine Learning model to predict the motor's health condition.

The system provides a modern industrial dashboard, user authentication, historical monitoring data, and AI-based fault prediction to help identify potential maintenance needs before failures occur.

---

## ✨ Features

* 🔐 User Login and Registration
* 📊 Industrial Dashboard
* ⚡ Real-Time Motor Parameter Simulation
* 🌡 Temperature Monitoring
* 📈 Voltage, Current, RPM and Power Monitoring
* 📉 Efficiency Calculation
* 🤖 AI-Based Motor Health Prediction
* ⚠ Predictive Maintenance Alerts
* 🗄 SQLite Database Storage
* 📋 Motor Data History
* 📱 Responsive Web Interface
* 🎨 Industrial Control Room UI

---

## 🛠 Technologies Used

### Backend

* Python
* Flask

### Frontend

* HTML5
* CSS3
* JavaScript
* Chart.js

### Database

* SQLite

### Machine Learning

* Scikit-learn
* Pandas
* NumPy
* Joblib

---

## 📂 Project Structure

```text
Industrial-Motor-Health-Monitoring
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── database
│   └── motor.db
│
├── dataset
│   └── motor_data.csv
│
├── models
│   ├── motor_model.pkl
│   └── encoder.pkl
│
├── templates
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── prediction.html
│   └── report.html
│
└── static
    ├── css
    │   └── style.css
    ├── js
    │   └── dashboard.js
    └── images
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/chalavemulanaveen-hub/Industrial-Motor-Health-Monitoring.git
```

Go to the project folder:

```bash
cd Industrial-Motor-Health-Monitoring
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Train the Machine Learning model:

```bash
python train_model.py
```

Run the application:

```bash
python app.py
```

Open your browser:

```
http://127.0.0.1:5000
```

---

## 🤖 Machine Learning Model

The project uses a **Random Forest Classifier** trained on motor operating parameters including:

* Voltage
* Current
* Temperature
* Vibration
* RPM
* Power
* Efficiency

### Prediction Categories

* ✅ Healthy
* ⚠ Warning
* 🔧 Maintenance Required

---

## 📊 Dashboard Modules

* Motor Monitoring Dashboard
* User Authentication
* AI Prediction Module
* Motor Performance Table
* Temperature Visualization
* Maintenance Status Display

---

## 🎯 Future Enhancements

* Live IoT Sensor Integration
* MQTT Communication
* Email & SMS Alerts
* PDF Report Generation
* Cloud Database Support
* Real-Time Analytics
* Role-Based Access Control
* Predictive Trend Analysis
* REST API Integration



## 👨‍💻 Author

" Chalavemula Naveen "

B.Tech – Electrical and Electronics Engineering (EEE)

Python Developer | Flask Developer | Machine Learning Enthusiast

GitHub: https://github.com/chalavemulanaveen-hub

---

## ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

Contributions, suggestions, and feedback are always welcome.
