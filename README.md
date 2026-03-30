# 🚖 Ride Fare Analytics & Driver Performance Engine

## 📌 Overview

This project is an end-to-end data analytics system that processes ride data, validates records, detects anomalies, and evaluates driver performance. It also includes a dashboard and API layer, making it a complete mini data engineering + analytics solution.

---

## 🎯 Features

* ✅ Driver data validation (ACTIVE drivers only)
* ✅ Ride data validation (valid, completed rides)
* 🚨 Anomaly detection:

  * High fare detection (>500)
  * Rapid rides detection (>2 rides within 2 minutes)
* 📊 Driver performance analytics
* 📈 Data visualization using charts
* 🌐 REST API using Flask
* 🖥️ Interactive dashboard using Streamlit
* 🧪 Unit testing with unittest

---

## 🏗️ Project Structure

```
ride_fare_project/
│
├── data/
│   ├── drivers.csv
│   ├── rides.csv
│
├── outputs/
│   ├── driver_performance.csv
│   ├── anomaly_report.csv
│
├── src/
│   ├── main.py
│   ├── loader.py
│   ├── validator.py
│   ├── anomaly_engine.py
│   ├── performance_engine.py
│   ├── visualizer.py
│
├── tests/
│   ├── test_validator.py
│   ├── test_anomaly_engine.py
│   ├── test_performance_engine.py
│
├── dashboard.py
├── app.py
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```
git clone https://github.com/your-username/ride-fare-project.git
cd ride-fare-project
```

### 2. Install dependencies

```
pip install pandas matplotlib streamlit flask requests
```

---

## ▶️ How to Run

### 1️⃣ Run Data Processing

```
python src/main.py
```

Outputs will be generated in:

```
outputs/
```

---

### 2️⃣ Run Unit Tests

```
python -m unittest discover tests -v
```

---

### 3️⃣ Run Dashboard (UI)

```
streamlit run dashboard.py
```

---

### 4️⃣ Run API (Backend)

```
python app.py
```

Access endpoints:

* http://127.0.0.1:5000/performance
* http://127.0.0.1:5000/anomalies

---

## 📊 Outputs

### driver_performance.csv

* driver_id
* total_rides
* total_earnings

### anomaly_report.csv

* ride_id
* driver_id
* fare_amount
* ride_time
* high_fare_flag
* rapid_ride_flag

---

## 🧠 System Architecture

```
Data (CSV)
   ↓
Validation Layer
   ↓
Anomaly Detection Engine
   ↓
Performance Engine
   ↓
Outputs (CSV)
   ↓
Flask API  ←→  Streamlit Dashboard
```

---

## 🧪 Test Coverage

* test_invalid_driver_rejected
* test_blocked_driver_rejected
* test_negative_fare_ignored
* test_high_fare_flag
* test_rapid_rides_flag
* test_driver_earnings_calculation

---

## 🚀 Tech Stack

* Python
* Pandas
* Matplotlib
* Streamlit
* Flask
* unittest

---

## 💡 Key Learnings

* Data validation pipelines
* Anomaly detection techniques
* REST API development
* Dashboard creation
* Clean project structuring

---

## 🎤 Interview Explanation

“I built an end-to-end ride analytics system that validates ride data, detects anomalies like high fares and rapid rides, calculates driver performance, and exposes results via APIs and a dashboard.”

------

## 📌 Future Improvements

* Add real-time data streaming
* Deploy on cloud (AWS / Render)
* Add authentication
* Improve UI/UX

---

