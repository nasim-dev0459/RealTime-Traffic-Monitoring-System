# Real-Time Traffic Monitoring & Speed Estimation System 🚦🏎️

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![YOLOv8](https://img.shields.io/badge/Model-YOLOv8-green.svg)](https://ultralytics.com/)
[![OpenCV](https://img.shields.io/badge/Library-OpenCV-orange.svg)](https://opencv.org/)

## 📌 Project Overview
This project is an AI-powered traffic management solution designed to detect vehicles, classify them (Car, Bus, Truck), and estimate their real-time speed. Using **Computer Vision** and **Deep Learning**, the system provides a robust way to monitor highway traffic and log data for further analysis. 

This was developed with a focus on high accuracy for **Intelligent Transportation Systems (ITS)** and is suitable for academic research or industrial internship portfolios.

---

## 🚀 Key Features
- **Object Detection & Classification:** Leverages **YOLOv8** to identify specific vehicle types (Car, Bus, Truck).
- **Dual-Line Speed Estimation:** Implements a precise entry-to-exit line crossing algorithm for higher accuracy.
- **Real-Time Data Logging:** Automatically records Vehicle ID, Type, Speed, and Timestamp into a `traffic_data_final.csv` file.
- **Overspeed Alert System:** Visual indicators (Red Bounding Boxes) alert when a vehicle exceeds the speed limit.
- **Optimized Tracking:** Uses a custom-built object tracker to maintain unique IDs and prevent double-counting.

---

## 🛠️ Tech Stack
- **Language:** Python
- **AI Framework:** Ultralytics YOLOv8
- **Computer Vision:** OpenCV, cvzone
- **Data Handling:** Pandas, CSV
- **Version Control:** Git & GitHub

---

## 📊 Visual Demonstration
![Project Demo](demo.gif) 
*(Note: Upload your demo.gif to the repo to see it here)*

---

## ⚙️ Installation & Usage

### 1. Clone the repository
```bash
git clone [https://github.com/nasim-dev0459/RealTime-Traffic-Monitoring-System.git](https://github.com/nasim-dev0459/RealTime-Traffic-Monitoring-System.git)
cd RealTime-Traffic-Monitoring-System
