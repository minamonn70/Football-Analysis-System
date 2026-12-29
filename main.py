import argparse
from pathlib import Path

from trackers import Tracker
from utils import read_video, save_video


def parse_args():
    parser = argparse.ArgumentParser(description="Detect and track objects in a football video.")
    parser.add_argument("--input", default="Input_videos/08fd33_4.mp4", help="Path to the input video.")
    parser.add_argument("--model", default="Models/best.pt", help="Path to the YOLO model weights.")
    parser.add_argument("--output", default="output_videos/output.avi", help="Path for the rendered video.")
    parser.add_argument("--no-save", action="store_true", help="Process frames without saving an output video.")
    return parser.parse_args()


def main():
    args = parse_args()
    input_path = Path(args.input)
    model_path = Path(args.model)

    if not input_path.is_file():
        raise FileNotFoundError(f"Input video not found: {input_path}")
    if not model_path.is_file():
        raise FileNotFoundError(f"YOLO model not found: {model_path}")

    video_frames = read_video(str(input_path))
    if not video_frames:
        raise RuntimeError(f"Could not read any frames from: {input_path}")

    tracker = Tracker(str(model_path))
    tracker.get_object_tracks(video_frames)

    if not args.no_save:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        save_video(video_frames, str(output_path))


if __name__ == "__main__":
    main()