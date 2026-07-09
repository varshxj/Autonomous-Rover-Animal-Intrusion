# Autonomous Rover for Real-Time Animal Intrusion Detection and Deterrence

> **Academic Project Title:** Robot-WSN Based Monitoring of Animal Activities in Agriculture Field with IoT

An autonomous agricultural monitoring rover designed to detect and deter animal intrusion in farmlands using computer vision, IoT, and Wireless Sensor Networks (WSN). The system employs MobileNet-SSD running on Raspberry Pi for real-time animal detection, communicates alerts via LoRa and Blynk IoT, and activates deterrent mechanisms such as a buzzer and water sprayer.

---

## Features

- Real-time animal detection using Raspberry Pi Camera
- MobileNet-SSD based object detection with OpenCV
- Autonomous rover using Rocker-Bogie chassis
- Long-range LoRa communication
- Blynk IoT notifications
- Automatic water sprayer and buzzer activation
- Rain detection using Rain Sensor
- Robot inclination monitoring using MPU6050
- Six-wheel all-terrain navigation

---

## Technologies Used

- Python
- OpenCV
- MobileNet-SSD
- Raspberry Pi 4
- Arduino Uno
- Arduino Nano
- LoRa SX1278
- Blynk IoT
- Embedded C

---

## Hardware Components

- Raspberry Pi 4 Model B
- Raspberry Pi Camera Module
- Arduino Uno
- Arduino Nano
- LoRa SX1278 Modules
- L298N Motor Driver
- Rocker-Bogie Chassis
- 6 DC Geared Motors
- Rain Sensor
- MPU6050 Accelerometer & Gyroscope
- Mini Water Pump
- Buzzer
- LCD Display
- Power Bank / Battery Pack

---

## Software Used

- Python
- OpenCV
- Arduino IDE
- Raspberry Pi OS
- Blynk Cloud
- VS Code

---

## Project Workflow

1. Raspberry Pi captures live video using the Pi Camera.
2. MobileNet-SSD detects animals in real time.
3. Detection results are processed using OpenCV.
4. Animal intrusion alerts are transmitted through LoRa communication.
5. Notifications are sent to the Blynk IoT dashboard.
6. Water sprayer and buzzer are activated automatically to deter animals.
7. Rain sensor and MPU6050 continuously monitor environmental and robot conditions.

---

## Folder Structure

```text
Autonomous-Rover-Animal-Intrusion-Detection
│
├── requirements.txt
├── Block_Diagram.jpg
│
├── Report
│   └── Final_Project_Report.docx
│
├── Code
│   └── autonomous_rover_for_animal_intrusion.py
│
└── Screenshots
    ├── Rover_and_Receiver.jpg
    ├── Animal_Detection_Output.jpg
    ├── Alert_Notification.jpg
    └── LoRa_Receiver_Output.jpg
```

---

## Results

- Successfully detected animals including cows, dogs, horses, and sheep using MobileNet-SSD.
- Achieved real-time object detection on Raspberry Pi with OpenCV.
- Implemented long-range LoRa communication for alert transmission.
- Displayed intrusion notifications through the Blynk IoT dashboard.
- Activated the water sprayer and buzzer automatically upon animal detection.
- Integrated rain sensing and robot tilt monitoring for improved field operation.

---

## Screenshots

### Rover and Receiver

<img src="screenshots/Rover_and_Receiver.jpg" width="450"/>

### Animal Detection Output

<img src="screenshots/Animal_Detection_Output.png" width="650"/>

### LoRa Receiver Output

<img src="screenshots/LoRa_Receiver_Output.jpg" width="450"/>

### Alert Notification

<img src="screenshots/Alert_Notification.png" width="650"/>

---

## Future Enhancements

- YOLO-based object detection
- Night vision camera integration
- Solar-powered charging
- GPS-based navigation
- Multi-robot coordination using WSN
- Cloud database integration
- Advanced AI-based animal classification

---

## Repository Note

Sensitive information such as API tokens, Wi-Fi credentials, and device authentication keys has been removed before publishing this repository.

---

## Author

**Varshini J**

B.E. Electronics and Communication Engineering

Jeppiaar Engineering College

Anna University
