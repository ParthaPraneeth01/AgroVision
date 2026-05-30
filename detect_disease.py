"""
detect_disease.py

Run inference using a trained YOLOv8 model.

Usage:
    python detect_disease.py --model best.pt --source image.jpg
    python detect_disease.py --model best.pt --source video.mp4
"""

from ultralytics import YOLO
import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True, help="Path to trained YOLOv8 weights (best.pt)")
    parser.add_argument("--source", required=True, help="Image, folder, video, or webcam source")
    args = parser.parse_args()

    model = YOLO(args.model)

    results = model.predict(
        source=args.source,
        conf=0.25,
        save=True,
        show=True
    )

    for result in results:
        if result.boxes is not None:
            for box in result.boxes:
                cls_id = int(box.cls[0])
                disease_name = model.names[cls_id]
                confidence = float(box.conf[0])

                print(
                    f"Disease: {disease_name} | "
                    f"Confidence: {confidence:.2%}"
                )


if __name__ == "__main__":
    main()
