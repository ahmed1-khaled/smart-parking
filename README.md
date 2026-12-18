# Smart Parking

[![Video validation](https://github.com/ahmed1-khaled/Smart-Parking-System/actions/workflows/smart-parking-validation.yml/badge.svg)](https://github.com/ahmed1-khaled/Smart-Parking-System/actions/workflows/smart-parking-validation.yml)

A parking space monitoring project that detects occupied and free spaces, tracks parking sessions, and prepares data for a Power BI dashboard.

![Smart Parking workflow](assets/smart-parking-workflow.svg)

## Main features

- Detect cars and free parking spaces with a YOLO model.
- Track parking spots across video frames.
- Record entry and exit events.
- Calculate parking session costs.
- Export parking activity data to CSV.
- Connect exported data to a Power BI dashboard.

## Requirements

- Python 3.8 or newer.
- A webcam or parking-lot video.
- Packages listed in `requirements.txt`.
- A compatible model file in the `Models` folder.

## Setup

Create a virtual environment and install the packages:

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the application

```bash
python main.py
```

Press `q` to close the video window.

## Configuration

Edit `Pricing/config.py` to choose the model file, video source, confidence threshold, and parking billing settings. The current personal configuration uses paths relative to the project folder and selects the V6 checkpoint with Test 4.

## Full-video validation

Run a headless validation over every frame in the configured video:

```bash
python tools/run_video_validation.py
```

The script runs YOLO inference, updates the parking tracker, and writes a dashboard-compatible CSV plus a JSON report under `validation/`. It does not open a video window.

A GitHub Actions workflow runs this validation when relevant files change on `main`, or manually from the Actions tab. Successful runs publish the JSON report and CSV as a downloadable artifact.

**Validation note:** This checks the model and tracking/data-export pipeline over the complete configured video. The existing session billing logic measures elapsed processing time; it does not reconstruct real parking duration from video timestamps. Review simulated revenue separately before treating it as a real-world estimate.

## Previous local check

A local first-frame CPU smoke test confirmed that the V6 model and Test 4 video could be opened and inference could complete. That single-frame result was only a smoke test, not a full-video benchmark.

## Attribution

This repository builds on the Smart Parking System project by Mohamed Khairy. The original project and its contributors are credited:

https://github.com/Mohamed-K7airy/Smart-Parking-System
