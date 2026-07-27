# 🖱️ AI Virtual Mouse

An AI-powered Virtual Mouse that allows users to control the computer mouse using hand gestures through a webcam. This project uses Computer Vision and Hand Tracking to perform mouse operations without a physical mouse.

## 📌 Features

- 🎯 Real-time hand detection
- 🖱️ Cursor movement using index finger
- 👆 Left Click
- 👉 Right Click
- 👆👆 Double Click
- 🤏 Drag and Drop
- 📜 Scroll Up & Scroll Down
- ⚡ Smooth cursor movement
- 📊 FPS Counter
- 🎨 Professional User Interface

## 🛠️ Technologies Used

- Python 3.11
- OpenCV
- MediaPipe
- NumPy
- PyAutoGUI

## 📂 Project Structure

```
AI_Virtual_Mouse/
│
├── HandTrackingModule.py
├── main.py
├── requirements.txt
├── README.md
└── assets/
```

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/IgAhmedd/AI_Virtual_Mouse.git
```

### Navigate to the Project

```bash
cd AI_Virtual_Mouse
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Project

```bash
python main.py
```

---

## 📦 Required Libraries

Install manually if needed:

```bash
pip install opencv-python
pip install mediapipe==0.10.14
pip install pyautogui
pip install numpy
```

---

## 🎮 Hand Gestures

| Gesture | Action |
|----------|--------|
| ☝️ Index Finger | Move Cursor |
| 🤏 Thumb + Index | Left Click |
| ✌️ Index + Middle | Right Click |
| 👍 Thumb + Middle | Double Click |
| 🤏 Hold Pinch | Drag & Drop |
| ✌️ Move Up/Down | Scroll |

---

## 📷 How It Works

1. Webcam captures live video.
2. MediaPipe detects hand landmarks.
3. HandTrackingModule extracts finger positions.
4. Finger gestures are recognized.
5. PyAutoGUI controls the system mouse.
- Voice Commands
- Multi-Hand Support
- Gesture Customization
- Volume Control
- Brightness Control
- Virtual Keyboard Integration

---

## 👨‍💻 Author

**Shaik Mohammad Ahmad**

B.Tech – Artificial Intelligence & Machine Learning

St. Mary's Group of Institutions, Hyderabad

GitHub: https://github.com/IgAhmedd

## Requirements.txt 
  opencv-python
  
  mediapipe==0.10.14
  
  numpy
  
  pyautogui

---

## Screenshots 
<img width="1536" height="1024" alt="ChatGPT Image Jul 27, 2026, 03_40_40 PM" src="https://github.com/user-attachments/assets/e23b369a-7640-46cf-9b5b-1e00dcd703d6" />





## ⭐ If you like this project

Give this repository a ⭐ Star on GitHub.
