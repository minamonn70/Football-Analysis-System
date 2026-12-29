import argparse
from pathlib import Path

from ultralytics import YOLO


def parse_args():
    parser = argparse.ArgumentParser(description="Run direct YOLO inference on a football video.")
    parser.add_argument("--input", default="Input_videos/08fd33_4.mp4", help="Path to the input video.")
    parser.add_argument("--model", default="Models/best.pt", help="Path to the YOLO model weights.")
    parser.add_argument("--conf", type=float, default=0.25, help="Detection confidence threshold.")
    return parser.parse_args()


def main():
    args = parse_args()
    input_path = Path(args.input)
    model_path = Path(args.model)

    if not input_path.is_file():
        raise FileNotFoundError(f"Input video not found: {input_path}")
    if not model_path.is_file():
        raise FileNotFoundError(f"YOLO model not found: {model_path}")

    model = YOLO(str(model_path))
    model.predict(str(input_path), conf=args.conf, save=True)


if __name__ == "__main__":
    main()