"""VisionTrack AI: webcam/video object detection and multi-object tracking."""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any

import cv2
from ultralytics import YOLO


def parse_source(value: str) -> int | str:
    """Treat a numeric source as a camera index; otherwise use it as a path/URL."""
    return int(value) if value.isdigit() else value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Detect, classify, and track objects from a camera or video."
    )
    parser.add_argument("--source", default="0", help="Camera index, video path, or stream URL.")
    parser.add_argument("--model", default="yolo11n.pt", help="Ultralytics detection model.")
    parser.add_argument("--confidence", type=float, default=0.35, help="Minimum confidence (0-1).")
    parser.add_argument("--tracker", default="bytetrack.yaml", help="Ultralytics tracker config.")
    parser.add_argument("--output", help="Optional path for an annotated MP4 output.")
    parser.add_argument("--jsonl", help="Optional JSONL path for robotics-friendly detections.")
    parser.add_argument("--device", default=None, help="Inference device, e.g. cpu, 0.")
    return parser


def write_telemetry(
    handle: Any,
    frame_number: int,
    timestamp_seconds: float,
    result: Any,
    frame_width: int,
    frame_height: int,
) -> None:
    """Write one JSON object per tracked detection, suitable for later ROS 2 bridging."""
    if handle is None or result.boxes is None:
        return

    boxes = result.boxes
    xyxy = boxes.xyxy.cpu().tolist()
    confidences = boxes.conf.cpu().tolist()
    class_ids = boxes.cls.int().cpu().tolist()
    track_ids = (
        boxes.id.int().cpu().tolist()
        if boxes.id is not None
        else [None] * len(xyxy)
    )
    names = result.names

    for coords, confidence, class_id, track_id in zip(
        xyxy, confidences, class_ids, track_ids
    ):
        x1, y1, x2, y2 = coords
        center_x = ((x1 + x2) / 2) / max(frame_width, 1)
        center_y = ((y1 + y2) / 2) / max(frame_height, 1)
        record = {
            "frame": frame_number,
            "timestamp_seconds": round(timestamp_seconds, 4),
            "track_id": track_id,
            "class_id": class_id,
            "label": names.get(class_id, str(class_id)),
            "confidence": round(float(confidence), 4),
            "bbox_xyxy": [round(float(value), 2) for value in coords],
            "center_normalized": [round(center_x, 6), round(center_y, 6)],
            "frame_size": [frame_width, frame_height],
        }
        handle.write(json.dumps(record) + "\n")
    handle.flush()


def main() -> int:
    args = build_parser().parse_args()
    if not 0 <= args.confidence <= 1:
        raise SystemExit("--confidence must be between 0 and 1.")

    model = YOLO(args.model)
    capture = cv2.VideoCapture(parse_source(args.source))
    if not capture.isOpened():
        raise SystemExit(f"Could not open video source: {args.source}")

    output_path = Path(args.output) if args.output else None
    jsonl_path = Path(args.jsonl) if args.jsonl else None
    writer = None
    telemetry = None
    frame_number = 0
    started = time.time()

    try:
        if jsonl_path:
            jsonl_path.parent.mkdir(parents=True, exist_ok=True)
            telemetry = jsonl_path.open("w", encoding="utf-8")

        while True:
            ok, frame = capture.read()
            if not ok:
                break

            frame_number += 1
            height, width = frame.shape[:2]
            inference_args = {
                "source": frame,
                "conf": args.confidence,
                "tracker": args.tracker,
                "persist": True,
                "verbose": False,
            }
            if args.device:
                inference_args["device"] = args.device

            result = model.track(**inference_args)[0]
            annotated = result.plot()

            if output_path:
                if writer is None:
                    output_path.parent.mkdir(parents=True, exist_ok=True)
                    fps = capture.get(cv2.CAP_PROP_FPS)
                    fps = fps if fps and fps > 0 else 25.0
                    codec = cv2.VideoWriter_fourcc(*"mp4v")
                    writer = cv2.VideoWriter(
                        str(output_path), codec, fps, (width, height)
                    )
                writer.write(annotated)

            write_telemetry(
                telemetry,
                frame_number,
                time.time() - started,
                result,
                width,
                height,
            )

            cv2.imshow("VisionTrack AI — press Q to quit", annotated)
            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break

    finally:
        capture.release()
        if writer is not None:
            writer.release()
        if telemetry is not None:
            telemetry.close()
        cv2.destroyAllWindows()

    print(f"Processed {frame_number} frames.")
    if output_path:
        print(f"Annotated video saved to: {output_path}")
    if jsonl_path:
        print(f"Detection telemetry saved to: {jsonl_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
