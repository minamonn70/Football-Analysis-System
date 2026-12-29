# Football Analysis System

A Python computer-vision project for detecting and tracking football players, goalkeepers, referees, and the ball in match videos. It uses Ultralytics YOLO for object detection and Supervision/ByteTrack for tracking.

## Features

- Load a local football video and run a YOLO model over its frames.
- Track detections with ByteTrack.
- Normalize goalkeeper detections to the player class for tracking.
- Run training experiments from a YOLO training notebook.
- Keep downloaded videos, models, and generated output outside the tracked source files.

## Project structure

| Path | Purpose |
| --- | --- |
| `main.py` | Main inference entry point |
| `yolo_inference.py` | Direct Ultralytics inference example |
| `trackers/tracker.py` | YOLO detection and ByteTrack integration |
| `utils/video_utils.py` | Video frame reading and saving helpers |
| `Models/` | Place the downloaded or trained YOLO weights here |
| `Input_videos/` | Place source match videos here |
| `output_videos/` | Generated video output |
| `training/` | Model training notebook |

## Requirements

- Windows 10/11
- Conda or Miniconda
- Python 3.11
- A CUDA-capable GPU is optional; CPU execution is supported but slower

## Setup

1. Clone the repository and open a terminal in the project root:

   ```powershell
   git clone https://github.com/minamonn70/Football-Analysis-System.git
   cd Football-Analysis-System
   ```

2. Create and activate the Conda environment:

   ```powershell
   conda env create -f environment.yml
   conda activate Football_Analysis
   ```

   To update an existing environment instead:

   ```powershell
   conda env update -f environment.yml --prune
   conda activate Football_Analysis
   ```

3. Copy a trained YOLO weights file to `Models/best.pt`.

4. Copy an input video to `Input_videos/`:

   ```text
   Input_videos/08fd33_4.mp4
   ```

## Run the project

The default entry point reads `Input_videos/08fd33_4.mp4` and processes it with `Models/best.pt`:

```powershell
python main.py
```

You can specify paths and tracking options from the command line:

```powershell
python main.py --input Input_videos/your_video.mp4 --model Models/best.pt --output output_videos/output.avi
```

Use `--no-save` to process frames without writing the output video:

```powershell
python main.py --input Input_videos/your_video.mp4 --model Models/best.pt --no-save
```

To run the simpler Ultralytics-only demo:

```powershell
python yolo_inference.py --input Input_videos/08fd33_4.mp4 --model Models/best.pt
```

The Ultralytics demo writes generated predictions to the default `runs/predict/` directory.

## Training

Open `training/football_training_yolo_v5.ipynb` in Jupyter or VS Code.

The notebook downloads a Roboflow dataset. Set its API key through an environment variable rather than placing it in a notebook or source file:

```powershell
$env:ROBOFLOW_API_KEY = "replace-with-your-own-key"
jupyter notebook
```

Then run the dataset cell. The notebook reads the key with `os.environ["ROBOFLOW_API_KEY"]`.

Do not commit a real API key. Use private environment variables or an untracked `.env` file and revoke keys that are accidentally exposed.

## Security and generated files

- No real credentials are currently stored in the tracked source files.
- `.gitignore` excludes videos, model weights, training runs, generated output, and environment-variable files.
- Keep `Models/`, `Input_videos/`, and `output_videos/` as local assets unless you intentionally configure large-file storage.
- Before committing, review staged changes with `git diff --cached --stat` and `git diff --cached`.

## Troubleshooting

- **`Models/best.pt` was not found:** Download or train the model and place its weights in `Models/`.
- **The input video cannot be opened:** Confirm the path and that the file is an MP4 or another OpenCV-supported format.
- **Import errors for `supervision`:** Update the Conda environment with `conda env update -f environment.yml --prune`.
- **Conda creation fails on Windows:** Recreate the environment from Conda Prompt and confirm that a supported 64-bit Python distribution is active.
