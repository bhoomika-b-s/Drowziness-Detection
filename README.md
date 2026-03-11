# Driver Drowsiness Detection System 🚗💤

## Overview

The **Driver Drowsiness Detection System** is a computer vision–based application that monitors a driver's facial features in real time to detect signs of drowsiness.
The system analyzes **eye closure and yawning patterns** using a webcam and triggers an alert when signs of fatigue are detected.

This project helps improve **road safety** by warning drivers before drowsiness leads to accidents.

---

## Features

* 👁 **Eye Closure Detection** – Detects when the driver's eyes remain closed for a certain duration.
* 😮 **Yawning Detection** – Identifies prolonged mouth opening indicating a yawn.
* 🔔 **Audio Alarm Alert** – Plays a continuous alarm when drowsiness is detected.
* 🚨 **Visual Warning System**

  * Flashing red screen effect
  * Red border around the video frame
  * On-screen alert messages
* 📷 **Real-Time Monitoring** using a webcam.

---

## Technologies Used

* **Python**
* **OpenCV**
* **MediaPipe**
* **NumPy**
* **Pygame (for alarm sound)**

---

## How It Works

1. The webcam captures live video of the user.
2. **MediaPipe Face Mesh** detects facial landmarks.
3. The system calculates:

   * **Eye Aspect Ratio (EAR)** to detect eye closure.
   * **Mouth Aspect Ratio (MAR)** to detect yawning.
4. If eyes remain closed or yawning persists for a defined time:

   * A **visual warning** is displayed.
   * An **alarm sound** is triggered.

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/drowsiness-detection.git
cd drowsiness-detection
```

### 2. Install Required Libraries

```bash
pip install opencv-python mediapipe numpy pygame
```

### 3. Add Alarm Sound

Place an **alarm.mp3** file in the project folder.

---

## Run the Project

```bash
python drowsiness_detection.py
```

Press **Q** to exit the application.

---

## Project Structure

```
drowsiness-detection/
│
├── drowsiness_detection.py
├── alarm.mp3
└── README.md
```

---

## Future Improvements

* Mobile or embedded implementation
* Integration with vehicle systems
* Machine learning model for improved accuracy
* Driver attention monitoring dashboard

---

## Applications

* Driver safety monitoring
* Fleet management systems
* Smart vehicle safety features
* Transportation and logistics monitoring

---

## Author

**Bhoomika B S**
Computer Science Engineering Student
Sahyadri College of Engineering and Management

---

⭐ If you found this project useful, consider giving it a **star**!
