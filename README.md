# 🛣️ Pothole Detection using YOLOv8

## 📌 Overview

This project implements a real-time pothole detection system using the YOLOv8 object detection model. The model is trained on a custom dataset to accurately detect potholes in road images, making it useful for smart transportation, road maintenance, and autonomous driving applications.

---

## 🚀 Features

- Real-time pothole detection using YOLOv8
- Custom-trained deep learning model
- GPU-accelerated training using NVIDIA RTX 3050 Laptop GPU
- High precision object detection
- Easy-to-use Python scripts for training and validation
- Custom dataset support

---

## 🛠️ Tech Stack

- Python 3.13
- YOLOv8 (Ultralytics)
- PyTorch
- CUDA
- OpenCV
- NumPy
- Roboflow

---

## 📂 Project Structure

```
Pothole-Detection-YOLOv8
│
├── datasets/
│   ├── train/
│   ├── valid/
│   ├── test/
│   └── data.yaml
│
├── runs/
│   └── detect/
│       └── runs/
│           └── train/
│               └── pothole_yolov8s/
│                   ├── weights/
│                   │   └── best.pt
│                   ├── results.png
│                   ├── results.csv
│                   ├── confusion_matrix.png
│                   └── ...
│
├── train.py
├── check.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Dataset

The model was trained using a custom pothole detection dataset exported from **Roboflow** in YOLOv8 format.

Dataset structure:

```
train/
valid/
test/
```

Number of Classes:

```
1
```

Class Name:

```
pothole
```

---

## ⚙️ Training Configuration

| Parameter | Value |
|-----------|------:|
| Model | YOLOv8s |
| Epochs | 94 |
| Image Size | 640 × 640 |
| Batch Size | 8 |
| Optimizer | AdamW |
| Learning Rate | 0.001 |
| Device | NVIDIA RTX 3050 Laptop GPU |

---

# 📈 Model Performance

| Metric | Score |
|---------|------:|
| Precision | **98.9%** |
| Recall | **76.5%** |
| mAP@50 | **82.7%** |
| mAP@50-95 | **55.9%** |

---

## 📷 Training Results

The repository contains:

- Confusion Matrix
- Precision Curve
- Recall Curve
- PR Curve
- F1 Curve
- Training Loss Graph
- Best Trained Model (`best.pt`)

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/ramkirubhakaranprakash/Pothole-Detection-YOLOv8.git
```

Move into the project folder

```bash
cd Pothole-Detection-YOLOv8
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Train the Model

```bash
python train.py
```

---

## ▶️ Check Installation

```bash
python check.py
```

---

## 📌 Future Improvements

- Real-time webcam detection
- Video inference
- Mobile deployment
- TensorRT optimization
- Edge device deployment
- Road condition monitoring dashboard

---

## 👨‍💻 Author

**Ram Kirubhakaran Prakash**

GitHub:
https://github.com/ramkirubhakaranprakash

---

## ⭐ If you found this project useful

Please consider giving it a ⭐ on GitHub.