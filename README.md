# 🍃 AeroSense - IoT-Based Air Quality & Pollution Monitoring Dashboard 📡

## Overview

AeroSense is an IoT-inspired Air Quality and Pollution Monitoring Dashboard designed to monitor environmental conditions in real time. The system collects air quality, temperature, and humidity data, analyzes pollution levels, generates alerts for hazardous conditions, and visualizes trends through an interactive dashboard.

This project demonstrates the integration of environmental monitoring, data analytics, IoT concepts, real-time visualization, and dashboard development. It is designed as both a hardware-compatible solution and a software-based simulation for learning and demonstration purposes.

---

## Problem Statement

Air pollution is one of the major environmental challenges affecting human health, productivity, and quality of life. Traditional air quality monitoring methods are often expensive and limited in coverage.

AeroSense aims to provide:

* Continuous air quality monitoring
* Pollution level classification
* Real-time environmental insights
* Alert generation for hazardous conditions
* Historical trend analysis
* Cloud-ready dashboard architecture

---

## Objectives

* Monitor Air Quality Index (AQI)
* Measure temperature and humidity
* Detect hazardous pollution conditions
* Generate warning alerts
* Log environmental data
* Visualize trends through interactive charts
* Demonstrate IoT-based environmental monitoring architecture

---

## Key Features

### Environmental Monitoring

* Air Quality Index (AQI) Tracking
* Temperature Monitoring
* Humidity Monitoring
* Pollution Classification

### Intelligent Alert System

* Good Air Quality Detection
* Moderate Pollution Alerts
* Poor Air Quality Warnings
* Hazardous Pollution Notifications

### Dashboard Analytics

* Live AQI Monitoring
* AQI Trend Visualization
* Temperature Analysis
* Humidity Analysis
* Historical Data Logs
* Interactive Charts

### Data Management

* CSV Data Logging
* Historical Record Storage
* Report Generation Support

### Simulation Support

* Hardware-Free Operation
* Virtual Sensor Data Generation
* Beginner-Friendly Implementation

---

## Technology Stack

### Frontend Dashboard

* Streamlit
* Plotly

### Backend & Data Processing

* Python
* Pandas
* NumPy

### Visualization

* Plotly
* Matplotlib

### IoT Hardware (Optional)

* ESP32
* MQ135 Air Quality Sensor
* DHT11 / DHT22 Sensor
* Buzzer
* LED Indicators

### Cloud Platforms (Optional)

* ThingSpeak
* Blynk
* MQTT

---

## System Architecture

```text
MQ135 Sensor / Simulation
            │
            ▼
      Data Acquisition
            │
            ▼
      AQI Processing
            │
            ▼
   Pollution Classification
            │
            ▼
      Alert Generation
            │
            ▼
      Data Logging
            │
            ▼
 Interactive Dashboard
            │
            ▼
 Reports & Analytics
```

---

## Project Structure

```text
AeroSense/
│
├── arduino_code/
│   └── air_quality_monitor.ino
│
├── dashboard/
│   └── app.py
│
├── python_simulation/
│   └── simulator.py
│
├── data/
│   └── air_quality_log.csv
│
├── outputs/
│   ├── charts/
│   └── reports/
│
├── images/
│
├── circuit_diagram/
│
├── docs/
│
├── README.md
├── requirements.txt
├── .gitignore
└── main.py
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/AeroSense.git
cd AeroSense
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Simulation

Generate virtual sensor data:

```bash
python main.py
```

This will:

* Simulate AQI readings
* Simulate temperature and humidity
* Classify pollution levels
* Generate alerts
* Store readings in CSV

---

## Running the Dashboard

Launch the Streamlit dashboard:

```bash
streamlit run dashboard/app.py
```

Open:

```text
http://localhost:8501
```

---

## Air Quality Classification

| AQI Range | Category  |
| --------- | --------- |
| 0 – 99    | Good      |
| 100 – 199 | Moderate  |
| 200 – 299 | Poor      |
| 300+      | Hazardous |

---

## Sample Dashboard Metrics

* AQI Level
* Temperature
* Humidity
* Pollution Status
* Alert Status
* Historical Trends
* AQI Gauge Meter

---

## Sample Output

```text
Time: 2026-06-14 16:40:00

AQI: 379
Temperature: 40°C
Humidity: 37%

Status: HAZARDOUS
Alert: YES
```

---

## Screenshots

Add screenshots in the images folder and embed them here.

### Dashboard

```text
images/dashboard.png
```

### AQI Trend Analysis

```text
images/aqi_chart.png
```

### Alert Monitoring

```text
images/alert_screen.png
```

### Simulation Output

```text
images/simulation_output.png
```

---

## Applications

* Smart Cities
* Environmental Monitoring
* Pollution Control Boards
* Schools and Universities
* Hospitals
* Industries
* Smart Buildings
* Research Projects

---

## Future Enhancements

* Real ESP32 Integration
* MQTT Communication
* ThingSpeak Cloud Integration
* Blynk Mobile Dashboard
* GPS-Based Pollution Mapping
* PM2.5 and PM10 Monitoring
* AI-Based Pollution Prediction
* Mobile Notifications
* Smart City Deployment

---

## Learning Outcomes

Through this project:

* Learned IoT system design principles
* Understood environmental monitoring concepts
* Built real-time dashboards
* Implemented data logging and analytics
* Developed pollution classification logic
* Explored cloud-ready IoT architecture
* Practiced GitHub project management

---

## Security Note

Never upload:

* API Keys
* Wi-Fi Credentials
* Secret Tokens
* Cloud Credentials

Use:

```text
.env
.env.example
```

for configuration management.

---

