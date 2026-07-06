from ultralytics import YOLO

def main():
    # Load YOLOv8 Small model
    model = YOLO("yolov8s.pt")

    # Train the model
    model.train(
        data="datasets/data.yaml",
        epochs=100,
        imgsz=640,
        batch=2,              # Safe for RTX 3050 (4GB) + 8GB RAM
        device=0,             # Use NVIDIA GPU
        workers=0,            # Prevent Windows multiprocessing issues
        optimizer="AdamW",
        lr0=0.001,
        weight_decay=0.0005,
        patience=20,
        pretrained=True,
        cache=False,          # Don't load entire dataset into RAM
        project="runs/train",
        name="pothole_yolov8s",
        exist_ok=True,
        verbose=True
    )

    # Validate the trained model
    metrics = model.val()

    print("\n==============================")
    print("Training Completed Successfully!")
    print("==============================")
    print(metrics)

if __name__ == "__main__":
    main()