from ultralytics import YOLO
import cv2
import numpy as np

print("Ultralytics Version Loaded Successfully!")
print("OpenCV Version:", cv2.__version__)
print("NumPy Version:", np.__version__)

model = YOLO("yolov8n.pt")

print("YOLOv8 model downloaded successfully!")