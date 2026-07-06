# 🛣️ Pothole Detection Using YOLOv8

A real-time pothole detection system built using **YOLOv8** and a custom dataset. The model detects potholes from road images and highlights them with bounding boxes and confidence scores, making it useful for intelligent road monitoring and maintenance systems.

---

## 📌 Project Overview

Road potholes are one of the leading causes of vehicle damage and road accidents. Manual road inspection is time-consuming and expensive.

This project uses **YOLOv8**, a state-of-the-art object detection model, to automatically detect potholes from road images with high accuracy.

---

## 🚀 Features

- ✅ Custom-trained YOLOv8 model
- ✅ Detects potholes from road images
- ✅ Draws bounding boxes around detected potholes
- ✅ Displays confidence scores
- ✅ Saves detection results automatically
- ✅ GPU-supported training (NVIDIA RTX 3050 Laptop GPU)
- ✅ Easy to test with any road image

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| YOLOv8 (Ultralytics) | Object Detection |
| OpenCV | Image Processing |
| PyTorch | Deep Learning Framework |
| NumPy | Numerical Computation |
| VS Code | Development Environment |
| Git & GitHub | Version Control |

---

## 📂 Project Structure

```
Pothole-Detection-YOLOv8/
│
├── datasets/
│   ├── train/
│   ├── valid/
│   ├── test/
│   └── data.yaml
│
├── demo/
│   ├── input.jpg
│   └── output.jpg
│
├── runs/
│   └── detect/
│
├── train.py
├── detect.py
├── check.py
├── requirements.txt
├── README.md
└── yolov8s.pt
```

---

## 📊 Model Performance

The model was trained on a custom pothole dataset.

| Metric | Value |
|---------|--------|
| Precision | **98.9%** |
| Recall | **76.5%** |
| mAP@50 | **82.7%** |
| mAP@50-95 | **55.9%** |
| Images Used | 85 |
| Total Instances | 183 |
| Epochs Completed | 94 |

---

## 📸 Detection Demo

### Input Image

![Input Image](demo/input.jpg)

---

### Output Image

![Output Image](demo/output.jpg)

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/ramkirubhakaranprakash/Pothole-Detection-YOLOv8.git

cd Pothole-Detection-YOLOv8
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Training

To train the model:

```bash
python train.py
```

The trained weights will be saved in:

```
runs/detect/runs/train/pothole_yolov8s/weights/
```

---

## 🔍 Detection

Place a test image in the project root (for example: `test.jpg`) and run:

```bash
python detect.py
```

The detected image will be saved in:

```
runs/detect/runs/detect/predict/
```

---

## 📈 Workflow

```
Road Image
      │
      ▼
Preprocessing
      │
      ▼
YOLOv8 Model
      │
      ▼
Pothole Detection
      │
      ▼
Bounding Box + Confidence Score
      │
      ▼
Output Image
```

---

## 🌍 Real-World Applications

- Smart Road Monitoring Systems
- Municipal Road Inspection
- Highway Maintenance
- Autonomous Vehicles
- Driver Assistance Systems (ADAS)
- Infrastructure Monitoring
- Insurance Damage Assessment
- Road Safety Analytics

---

## 🔮 Future Improvements

- Real-time webcam detection
- Video pothole detection
- GPS-based pothole mapping
- Mobile application integration
- Cloud deployment
- Severity classification of potholes
- Distance estimation
- Dashboard for road maintenance authorities

---

## 📷 Sample Output

The trained model successfully detects potholes with bounding boxes and confidence scores.

Example Output:

- ✔️ Detected Objects: **1 Pothole**
- ✔️ Confidence Score Displayed
- ✔️ Output Image Saved Automatically

---

## 👨‍💻 Author

**Ram Kirubhakaran Prakash**

GitHub:
https://github.com/ramkirubhakaranprakash

LinkedIn:
(Add your LinkedIn profile here)

---

## ⭐ If you found this project useful, please consider giving it a Star!
