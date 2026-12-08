# VisionTrack AI — Real-Time Object Detection & Tracking

A practical computer-vision project that detects objects from a webcam or video, classifies them, tracks them across frames, and can export structured position data for future robotics integration.

## Features

- Real-time object detection with Ultralytics YOLO.
- Object labels and confidence scores.
- Persistent object IDs using ByteTrack.
- Webcam and video-file input.
- Optional annotated video output.
- Optional JSON Lines telemetry with class, confidence, tracking ID, bounding box, and normalized center coordinates.
- Robotics-friendly output format that can later be bridged to ROS 2 or a microcontroller.

## Architecture

```text
Camera / Video
     |
     v
 OpenCV frame capture
     |
     v
 YOLO detection + ByteTrack tracking
     |
     +------> Annotated video window
     |
     +------> Optional JSONL telemetry
                    |
                    v
             Future ROS 2 adapter
                    |
                    v
                Robot system
```

## Requirements

- Python 3.10 or newer
- A webcam or video file
- CPU works; a compatible GPU makes inference faster

## Setup

```bash
cd projects/visiontrack-ai
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

## Run

Use the default webcam:

```bash
python app.py
```

Use a video file:

```bash
python app.py --source path/to/video.mp4
```

Save an annotated video:

```bash
python app.py --source 0 --output output/tracked.mp4
```

Export robot-friendly telemetry:

```bash
python app.py --source 0 --jsonl output/detections.jsonl
```

Press **Q** or **Esc** to stop.

The first run downloads the configured YOLO model weights. You can choose a different Ultralytics model with `--model`, for example `yolo11n.pt`, if supported by your installed Ultralytics version.

## Telemetry format

Each JSONL line represents one tracked object in one frame:

```json
{
  "frame": 42,
  "timestamp_seconds": 1.4,
  "track_id": 3,
  "class_id": 0,
  "label": "person",
  "confidence": 0.91,
  "bbox_xyxy": [120, 80, 310, 440],
  "center_normalized": [0.336, 0.481],
  "frame_size": [640, 480]
}
```

Normalized center coordinates range from 0 to 1. They describe image position, not real-world distance. A robot will need camera calibration, depth sensing or another ranging method, coordinate transforms, and safety checks before using detections for physical movement.

## Project structure

```text
visiontrack-ai/
├── app.py
├── requirements.txt
├── .gitignore
└── output/
```

## Next development milestones

1. Add a configurable class allow-list and detection zones.
2. Add camera calibration and depth estimation.
3. Build a ROS 2 publisher for detection messages.
4. Test with a simulated robot before connecting physical motors.
5. Add obstacle avoidance and emergency-stop logic independently of object detection.

## Safety and limitations

This is a learning and perception project, not a safety-rated robotics system. Detection can fail under poor lighting, occlusion, motion blur, or unfamiliar objects. Do not connect its raw output directly to motor control. Use independent collision avoidance, speed limits, watchdogs, and an emergency stop.

## License

MIT
