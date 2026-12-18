# Validation Report

**Run date:** December 18, 2026  
**Execution environment:** GitHub Actions, Ubuntu, CPU  
**Model:** `Models/V6 best.pt`  
**Input:** `Input Videos/Test 4.mp4`

## Full-video results

The automated validation processed the complete configured video and completed the model inference, parking tracker, and dashboard data-export steps.

| Metric | Result |
|---|---:|
| Video resolution | 1100 × 720 |
| Video frame rate | 24 FPS |
| Total video frames | 679 |
| Frames processed | 679 |
| Frame-level detections | 46,302 |
| `free` detections | 8,462 |
| `car` detections | 37,840 |
| Tracked spots reported by the tracker | 61 |
| Completed sessions reported by the tracker | 15 |
| Dashboard CSV rows | 46,302 |
| Average occupancy reported by the collector | 81.7% |
| Maximum occupancy reported by the collector | 84.3% |
| Processing time | 51.57 seconds |

The values above are pipeline output for this one video, not general accuracy or real-world parking performance. Detection counts are frame-level counts; the same object may be detected in many frames.

## Downloadable outputs

The workflow uploaded the JSON report and dashboard CSV as an artifact:

[Download the full-video validation artifact](https://github.com/ahmed1-khaled/Smart-Parking-System/actions/runs/50246472121/artifacts/17203979474)

The artifact contains:
- `parking_test4_report.json`
- `parking_simulation_data.csv`

## Scope and limitations

- Every frame in Test 4 was decoded and passed through the YOLO model.
- The parking tracker and dashboard data collector ran for the full video.
- The CSV export was generated and uploaded successfully.
- The interactive OpenCV display and live webcam path were not tested by this headless run.
- Session duration and simulated revenue in the existing code use processing wall-clock time, not timestamps reconstructed from the source video. Revenue values must not be treated as real billing results without correcting that logic.
- This is a functional pipeline test on one sample video, not a benchmark of precision, recall, or generalization to new parking lots.

## Earlier local smoke test

A previous local first-frame CPU smoke test also confirmed that the V6 model and Test 4 video could be opened and inference could complete. The full-video run documented above was performed on a hosted GitHub Actions runner, not on the local Windows PC.
