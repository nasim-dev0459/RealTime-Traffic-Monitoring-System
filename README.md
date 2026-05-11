# 🚦 Real-Time Traffic Monitoring & Speed Estimation System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/YOLOv8-Object%20Detection-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-orange?style=for-the-badge&logo=opencv" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" />
</p>

---

## 📌 Project Description

The **Real-Time Traffic Monitoring & Speed Estimation System** is an AI-powered intelligent traffic analysis solution developed using **Computer Vision** and **Deep Learning** technologies.

This project detects and tracks moving vehicles from highway traffic videos, classifies vehicle types, estimates their speed in real time, and stores the traffic data automatically for future analysis.

The system is designed for:

* 🚗 Smart Traffic Monitoring
* 🚓 Over-Speed Vehicle Detection
* 🛣️ Intelligent Transportation Systems (ITS)
* 🎓 Academic & Final Year Projects
* 🏭 Research and Industrial Demonstrations

The project uses the powerful **YOLOv8 Object Detection Model** combined with **OpenCV** for real-time processing and tracking.

---

# ✨ Features

## 🚘 Vehicle Detection & Classification

* Detects multiple vehicles in real time
* Identifies:

  * Car
  * Bus
  * Truck
  * Motorcycle *(if added in model)*

---

## 🧠 AI-Based Object Tracking

* Assigns unique IDs to every detected vehicle
* Prevents duplicate counting
* Maintains smooth tracking between frames

---

## ⚡ Real-Time Speed Estimation

* Calculates vehicle speed using:

  * Dual-Line Crossing Technique
  * Frame Time Difference
* Displays speed instantly on screen

---

## 🚨 Overspeed Detection

* Detects vehicles exceeding speed limit
* Highlights overspeed vehicles using:

  * 🔴 Red Bounding Boxes
  * Speed Warning Labels

---

## 📊 Traffic Data Logging

Automatically stores:

* Vehicle ID
* Vehicle Type
* Speed
* Date & Time

Saved into:

```bash
traffic_data_final.csv
```

---

## 🎥 Video Processing

Supports:

* Highway traffic videos
* CCTV footage
* Traffic surveillance recordings

---

# 🛠️ Technologies Used

| Technology   | Purpose                   |
| ------------ | ------------------------- |
| Python       | Core Programming Language |
| YOLOv8       | Vehicle Detection         |
| OpenCV       | Video Processing          |
| cvzone       | Visualization             |
| Pandas       | Data Handling             |
| CSV          | Traffic Data Logging      |
| Git & GitHub | Version Control           |

---

# 📂 Project Structure

```bash
RealTime-Traffic-Monitoring-System/
│
├── main.py
├── tracker.py
├── requirements.txt
├── README.md
├── Highway Traffic.mp4
├── traffic_data_final.csv
├── bus.jpg
│
├── runs/
│
├── Demo GIF/
│   └── AI-based Traffic Management System.gif
│
└── __pycache__/
```

---

# 🚀 Installation Guide

## 1️⃣ Clone Repository

```bash
git clone https://github.com/nasim-dev0459/RealTime-Traffic-Monitoring-System.git
```

---

## 2️⃣ Move Into Project Folder

```bash
cd RealTime-Traffic-Monitoring-System
```

---

## 3️⃣ Create Virtual Environment (Optional)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run The Project

```bash
python main.py
```

---

# 📸 Project Demonstration

## 🎞️ Demo GIF

<p align="center">
  <img src="Demo GIF/AI-based Traffic Management System.gif" width="900"/>
</p>

---

# 📈 System Workflow

```text
Traffic Video Input
        ↓
Vehicle Detection using YOLOv8
        ↓
Object Tracking
        ↓
Line Crossing Detection
        ↓
Speed Calculation
        ↓
Overspeed Alert
        ↓
Traffic Data Logging
```

---

# 🧪 Future Improvements

* 🌐 Live CCTV Camera Integration
* ☁️ Cloud Database Support
* 📱 Web Dashboard
* 📊 Real-Time Analytics Panel
* 🔔 SMS/Email Alert System
* 🚦 Smart Traffic Signal Automation

---

# 🎯 Learning Outcomes

Through this project, I learned:

* Deep Learning based Object Detection
* Real-Time Computer Vision
* Vehicle Tracking Algorithms
* Traffic Analysis Systems
* Data Logging & Visualization
* Python Project Deployment

---

# 💻 Requirements

```bash
Python 3.11+
OpenCV
Ultralytics
cvzone
Pandas
NumPy
```

---

# 🤝 Contributing

Contributions are welcome.

If you would like to improve this project:

1. Fork the repository
2. Create a new branch
3. Commit changes
4. Submit a Pull Request

---

# 📜 License

This project is developed for:

* Educational Purposes
* Research
* Portfolio Showcase

---

# 👨‍💻 Developer

### Md Nasim Hawlader

Computer Engineering Student
Passionate about:

* Artificial Intelligence
* Computer Vision
* Machine Learning
* Software Development

---

# ⭐ Support

If you like this project, please give it a ⭐ on GitHub.
It helps motivate future development and improvements. 🚀
