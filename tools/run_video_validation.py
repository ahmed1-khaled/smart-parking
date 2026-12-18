"""Run a headless full-video validation of the Smart Parking pipeline.

This script processes every frame in the configured video, runs YOLO inference,
updates the parking-session tracker, and exports the dashboard-compatible CSV.
It does not open a GUI window.
"""

from __future__ import annotations

import json
import os
import sys
import time
from collections import Counter
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import cv2
from ultralytics import YOLO

from Pricing.config import (
    MODEL_PATH,
    VIDEO_SOURCE,
    CONF_THRESHOLD,
    COST_PER_INTERVAL,
    INTERVAL_SECONDS,
    EMPTY_CONFIRM_FRAMES,
    OCCUPIED_CONFIRM_FRAMES,
)
from Pricing.data import ParkingDataCollector
from Pricing.parking_manager import ParkingManager


def main() -> int:
    model_path = Path(MODEL_PATH)
    video_path = Path(VIDEO_SOURCE)

    if not model_path.is_file():
        raise FileNotFoundError(f"Model checkpoint not found: {model_path}")
    if not video_path.is_file():
        raise FileNotFoundError(f"Input video not found: {video_path}")

    print(f"Model: {model_path}")
    print(f"Video: {video_path}")

    model = YOLO(str(model_path))
    print(f"Model classes: {model.names}")

    capture = cv2.VideoCapture(str(video_path))
    if not capture.isOpened():
        raise RuntimeError(f"Could not open video: {video_path}")

    fps = float(capture.get(cv2.CAP_PROP_FPS) or 0)
    expected_frames = int(capture.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
    height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)

    manager = ParkingManager(
        COST_PER_INTERVAL,
        INTERVAL_SECONDS,
        EMPTY_CONFIRM_FRAMES,
        OCCUPIED_CONFIRM_FRAMES,
    )
    collector = ParkingDataCollector()
    detection_counts: Counter[str] = Counter()
    frames_processed = 0
    detections_total = 0
    started = time.perf_counter()

    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                break

            result = model.predict(
                frame,
                conf=CONF_THRESHOLD,
                iou=0.5,
                verbose=False,
            )[0]
            boxes = result.boxes

            xyxy = []
            class_names = []
            if boxes is not None and len(boxes) > 0:
                xyxy = boxes.xyxy.cpu().numpy()
                class_ids = boxes.cls.cpu().numpy().astype(int)
                class_names = [str(model.names[int(class_id)]) for class_id in class_ids]
                detection_counts.update(class_names)
                detections_total += len(class_names)

            manager.update_frame(xyxy, class_names)

            completed_revenue = sum(
                session["total_cost"] for session in manager.completed_sessions
            )
            live_revenue = sum(
                manager.get_current_cost(spot_id) for spot_id in manager.spots
            )
            active_cars = sum(1 for spot in manager.spots.values() if spot.occupied)
            total_cars = len(manager.completed_sessions) + active_cars

            if boxes is not None:
                collector.process_frame(
                    boxes,
                    model.names,
                    frame.shape,
                    total_revenue=completed_revenue + live_revenue,
                    total_cars=total_cars,
                )

            frames_processed += 1
            if frames_processed % 100 == 0:
                print(
                    f"Processed {frames_processed}/{expected_frames or '?'} frames; "
                    f"detections so far: {detections_total}"
                )
    finally:
        capture.release()

    elapsed = time.perf_counter() - started
    if frames_processed == 0:
        raise RuntimeError("The configured video produced no readable frames.")

    output_dir = Path("validation")
    output_dir.mkdir(parents=True, exist_ok=True)
    csv_dir = output_dir / "output"
    csv_path = collector.save_to_csv(str(csv_dir))

    report = {
        "status": "completed",
        "model_path": str(model_path),
        "video_path": str(video_path),
        "video_metadata": {
            "fps": fps,
            "expected_frames": expected_frames,
            "width": width,
            "height": height,
        },
        "frames_processed": frames_processed,
        "detections_total": detections_total,
        "detections_by_class": dict(detection_counts),
        "tracked_spots": len(manager.spots),
        "completed_sessions": len(manager.completed_sessions),
        "active_sessions": sum(1 for spot in manager.spots.values() if spot.occupied),
        "dashboard_rows": len(collector.rows),
        "collector_summary": collector.get_summary(),
        "elapsed_seconds": round(elapsed, 2),
        "csv_path": str(csv_path) if csv_path else None,
        "note": (
            "Full-video inference and application tracking/data-export smoke test. "
            "Session duration and simulated revenue are based on processing runtime, "
            "not reconstructed video timestamps; review these business metrics separately."
        ),
    }

    report_path = output_dir / "parking_test4_report.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(json.dumps(report, indent=2))
    print(f"Validation report: {report_path.resolve()}")
    print(f"Dashboard CSV: {Path(csv_path).resolve() if csv_path else 'not generated'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
