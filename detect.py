from ultralytics import YOLO

def main():
    # Load the trained model
    model = YOLO("runs/detect/runs/train/pothole_yolov8s/weights/best.pt")

    # Run detection
    results = model.predict(
        source="test.jpg",   # Test image
        imgsz=640,
        conf=0.25,
        device=0,                    # RTX 3050 GPU
        save=True,                   # Save output image
        save_txt=True,               # Save detection labels
        save_conf=True,              # Save confidence scores
        show=False,
        project="runs/detect",
        name="predict",
        exist_ok=True
    )

    print("\n====================================")
    print("✅ Detection Completed Successfully!")
    print("====================================")
    print("Output saved in:")
    print("runs/detect/predict/")
    print("====================================")

if __name__ == "__main__":
    main()