# Real-Time Facial Beauty Analyzer Using Golden Ratio

## About the Project

This project is a real-time facial beauty analyzer developed using Python, OpenCV, and MediaPipe Face Mesh. The application captures a person's face through a webcam, detects important facial landmarks, and compares facial proportions with the Golden Ratio (1.618), which is closely related to the Fibonacci sequence.

The system calculates different facial measurements and uses them to generate a beauty score. The project is mainly developed to understand how mathematics, computer vision, and image processing can be combined in a real-world application.

---

## Objective

The main objective of this project is to analyze facial proportions in real time using a webcam and compare those proportions with the Golden Ratio to estimate a facial beauty score.

---

## Features

- Real-time webcam capture
- Automatic face detection
- Face landmark detection using MediaPipe Face Mesh
- Facial measurement calculation
- Golden Ratio comparison
- Beauty score generation
- Live score display on the webcam screen
- Simple and user-friendly interface

---

## Technologies Used

- Python 3.12
- OpenCV
- MediaPipe Face Mesh
- NumPy

---

## Project Structure

```
BeautyAnalyzer/
│
├── main.py
├── beauty_score.py
├── requirements.txt
└── README.md
```

---

## How It Works

1. The webcam captures the user's face.
2. MediaPipe detects facial landmarks.
3. Important landmark points are selected.
4. Different facial distances are calculated.
5. Facial ratios are compared with the Golden Ratio (1.618).
6. A beauty score is calculated.
7. The result is displayed on the screen in real time.

---

## Installation

Clone the project or download the source code.

Install the required packages:

```bash
pip install -r requirements.txt
```

If you are creating the environment manually:

```bash
pip install opencv-python mediapipe numpy
```

Run the project:

```bash
python main.py
```

---

## Golden Ratio

The Golden Ratio is approximately **1.618**.

It is a mathematical ratio that appears in nature, architecture, art, and is often discussed in studies of facial proportions.

In this project, several facial measurements are compared with this value to estimate how closely the detected facial proportions match the Golden Ratio.

---

## Output

The application displays:

- Facial landmarks
- Face measurements
- Golden Ratio values
- Beauty score
- Live webcam preview

---

## Applications

- Educational projects
- Computer Vision learning
- Face analysis
- Image processing demonstrations
- AI and machine learning mini projects

---

## Future Improvements

Some features that can be added in future versions include:

- Face symmetry analysis
- Skin quality detection
- Age estimation
- Emotion recognition
- Hairstyle suggestions
- Face shape identification
- Better graphical interface
- Mobile application support

---

## Limitations

- The score is only an estimation based on facial proportions.
- Lighting conditions can affect landmark detection.
- Camera quality may influence accuracy.
- This project should not be considered a scientific measurement of beauty.

---

## Learning Outcome

Through this project, I learned about:

- Computer Vision
- OpenCV
- MediaPipe Face Mesh
- Facial landmark detection
- Image processing
- Real-time webcam applications
- Mathematical applications of the Golden Ratio
- Python project development

---

## Author

**Muhammed Rizwan**

B.Tech Student

Mini Project – Real-Time Facial Beauty Analyzer Using Golden Ratio
