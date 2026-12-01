import argparse
from visiontrack.config import get_settings
from visiontrack.core.detector import ObjectDetector

def main():
    parser = argparse.ArgumentParser(description="VisionTrack AI command line")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("detect", "track"):
        cmd = sub.add_parser(name)
        cmd.add_argument("--source", required=True)
    args = parser.parse_args()
    s = get_settings()
    detector = ObjectDetector(s.VISIONTRACK_MODEL, s.VISIONTRACK_CONFIDENCE,
                              s.VISIONTRACK_IOU, s.VISIONTRACK_DEVICE)
    if args.command == "detect":
        detections = detector.detect(args.source)
        print({"count": len(detections), "detections": [d.to_dict() for d in detections]})
    else:
        result = detector.track_video(args.source, s.VISIONTRACK_TRACKER)
        print({"frames_processed": result["frames_processed"]})

if __name__ == "__main__":
    main()
