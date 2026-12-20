from ultralytics import YOLO

def main():
    # Load the trained YOLOv8 model
    model = YOLO("models/vision/best.pt")

    # Validate the model
    metrics = model.val(data="data.yaml")

    # Display evaluation metrics
    print("\nVision Model Evaluation")
    print("-----------------------")
    print(f"Precision:       {metrics.box.mp:.4f}")
    print(f"Recall:          {metrics.box.mr:.4f}")
    print(f"mAP@0.5:         {metrics.box.map50:.4f}")
    print(f"mAP@0.5:0.95:    {metrics.box.map:.4f}")

if __name__ == "__main__":
    main()