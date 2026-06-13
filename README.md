# 🚗 IoT Vehicle Tracking & Theft Prevention System

## 📌 Overview

The IoT Vehicle Tracking & Theft Prevention System is a Streamlit-based application designed to simulate real-time vehicle monitoring and security operations. The project demonstrates how GPS-enabled vehicle tracking systems can be used to monitor vehicle movement, detect unauthorized location changes, and generate alerts when a vehicle exits a predefined safe zone.

This project was developed as an IoT-focused solution that combines GPS simulation, geofencing, interactive maps, automated logging, and report generation into a single user-friendly dashboard.

---

## 🎯 Problem Statement

Vehicle theft and unauthorized vehicle movement are major concerns for both individual vehicle owners and fleet management companies. Traditional monitoring methods often fail to provide real-time visibility and timely alerts.

This project addresses these challenges by providing:

* Real-time vehicle location monitoring
* Geofence-based theft detection
* Interactive dashboard visualization
* Vehicle activity logging
* Automated report generation

---

## 🚀 Features

✅ GPS Location Simulation

✅ Interactive Vehicle Tracking Map

✅ Geofence-Based Theft Detection

✅ Vehicle Safety Status Monitoring

✅ Real-Time Vehicle Position Updates

✅ CSV-Based Data Logging

✅ PDF Report Generation

✅ Streamlit Dashboard Interface

✅ Modular Python Architecture

✅ GitHub Ready Documentation

---

## 🛠️ Tech Stack

| Technology | Purpose                       |
| ---------- | ----------------------------- |
| Python     | Core Programming              |
| Streamlit  | Dashboard Development         |
| Folium     | Interactive Maps              |
| Geopy      | Geofence Distance Calculation |
| Pandas     | Data Management               |
| ReportLab  | PDF Report Generation         |

---

## 📂 Project Structure

```text
IoT-Vehicle-Tracking-Theft-Prevention-System/

│
├── app.py
├── vehicle_simulator.py
├── geofence.py
├── alerts.py
├── report_generator.py
├── requirements.txt
├── README.md
│
├── data/
│   └── vehicle_log.csv
│
├── outputs/
│   └── report.pdf
│
├── images/
│   ├── image1.png
│   ├── image2.png
│   ├── image3.png
│   ├── image4.png
│   ├── image5.png
│   └── image6.png
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/IoT-Vehicle-Tracking-Theft-Prevention-System.git
```

### Navigate to Project

```bash
cd IoT-Vehicle-Tracking-Theft-Prevention-System
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

## 🔄 System Workflow

```text
GPS Simulation
        ↓
Vehicle Location Generation
        ↓
Geofence Detection
        ↓
Safety Status Evaluation
        ↓
Alert Generation
        ↓
Dashboard Visualization
        ↓
CSV Logging & PDF Reporting
```

---

## 🛡️ Theft Detection Logic

The system continuously checks whether the vehicle remains within a predefined safe zone.

### Safe Condition

```text
Vehicle Inside Geofence
```

Result:

```text
✅ Vehicle Safe
```

### Alert Condition

```text
Vehicle Outside Geofence
```

Result:

```text
🚨 Theft Alert! Vehicle Left Safe Zone
```

---

## 📊 Dashboard Preview

### Dashboard Home

![Dashboard](images/image1.png)

### Vehicle Information

![Vehicle Information](images/image2.png)

### Live Tracking Map

![Live Map](images/image3.png)

### Theft Detection Status

![Theft Alert](images/image4.png)

### Vehicle Logs

![Vehicle Logs](images/image5.png)

### PDF Report Generation

![PDF Report](images/image6.png)

---

## 📄 Generated Outputs

### CSV Log

The system automatically stores vehicle activity logs including:

* Timestamp
* Latitude
* Longitude
* Vehicle Status

File Location:

```text
data/vehicle_log.csv
```

### PDF Report

The system can generate downloadable vehicle tracking reports.

File Location:

```text
outputs/report.pdf
```

---

## 🌍 Real-World Applications

* Vehicle Theft Prevention
* Fleet Management Systems
* Logistics & Transportation Tracking
* School Bus Monitoring
* Delivery Vehicle Tracking
* Smart Transportation Solutions
* IoT-Based Vehicle Security

---

## 📈 Future Enhancements

* ESP32 Hardware Integration
* Real GPS Module Support
* MQTT Cloud Communication
* Multiple Vehicle Tracking
* Route History Visualization
* Email & SMS Alerts
* Firebase Database Integration
* Live Vehicle Analytics Dashboard
* Engine Lock/Unlock Functionality

---

## 💡 Learning Outcomes

Through this project, the following concepts were explored:

* Internet of Things (IoT)
* Vehicle Telematics
* Geofencing
* GPS Tracking Systems
* Dashboard Development
* Data Logging
* Report Automation
* Python Application Development

---

## 👨‍💻 Author

**Sai Hema**

IoT & Software Development Enthusiast

Passionate about building real-world projects using Python, IoT, Data Science, and Web Technologies.

---

## ⭐ Support

If you found this project useful, consider giving the repository a star ⭐ and sharing your feedback.

---

### Built with ❤️ using Python, Streamlit, Folium, Geopy, Pandas, and ReportLab.
