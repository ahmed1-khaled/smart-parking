# Smart Parking System

A parking space monitoring project that detects occupied and free spaces, tracks parking sessions, and prepares data for a Power BI dashboard.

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
- Packages listed in requirements.txt.
- A compatible model file in the Models folder.

## Setup

Create a virtual environment and install the packages:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```


## Run

```bash
python main.py
```

Press q to close the video window.

## Configuration

Edit Pricing/config.py to choose the model file, video source, confidence threshold, and parking billing settings. Paths are relative to the project folder.

## Local validation

The V6 model was checked with the configured Test 4 video. The model loaded, read the first frame, and returned detections for car and free spaces. See LOCAL_VALIDATION.md for the scope and limits.

## Attribution

This repository is an official fork of the original Smart Parking System by Mohamed Khairy:

https://github.com/Mohamed-K7airy/Smart-Parking-System

The upstream project and its original contributors are credited. This fork keeps its changes separate from the upstream repository.
