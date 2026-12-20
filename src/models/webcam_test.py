from ultralytics import YOLO

def main():
    # Load the trained YOLOv8 model
    model = YOLO("models/vision/best.pt")

    # Run real-time detection using the default webcam
    model.predict(
        source=0,
        imgsz=512,
        conf=0.5,
        show=True
    )

if __name__ == "__main__":
    main()