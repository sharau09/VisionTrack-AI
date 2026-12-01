from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

@dataclass
class Detection:
    class_id: int
    class_name: str
    confidence: float
    bbox_xyxy: list[float]
    track_id: int | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

class ObjectDetector:
    def __init__(self, model_path: str = "yolo11n.pt", confidence: float = 0.35,
                 iou: float = 0.50, device: str = "cpu"):
        # Import lazily so API metadata and health checks work without loading ML dependencies.
        try:
            from ultralytics import YOLO
        except ImportError as exc:
            raise RuntimeError(
                "Ultralytics is required for inference. Install project dependencies with "
                "'pip install -r requirements.txt'."
            ) from exc
        self.model_path = model_path
        self.confidence = confidence
        self.iou = iou
        self.device = device
        self._model = YOLO(model_path)

    def detect(self, source: str | Path, classes: list[int] | None = None) -> list[Detection]:
        results = self._model.predict(
            source=str(source), conf=self.confidence, iou=self.iou,
            device=self.device, classes=classes, verbose=False
        )
        output: list[Detection] = []
        for result in results:
            if result.boxes is None:
                continue
            for box in result.boxes:
                class_id = int(box.cls.item())
                output.append(Detection(
                    class_id=class_id,
                    class_name=str(result.names[class_id]),
                    confidence=float(box.conf.item()),
                    bbox_xyxy=[float(v) for v in box.xyxy[0].tolist()]
                ))
        return output

    def track_video(self, source: str | Path, tracker: str = "bytetrack.yaml") -> dict[str, Any]:
        results = self._model.track(
            source=str(source), tracker=tracker, persist=True,
            conf=self.confidence, iou=self.iou, device=self.device,
            stream=True, verbose=False
        )
        frames = []
        for frame_index, result in enumerate(results):
            detections = []
            if result.boxes is not None:
                for box in result.boxes:
                    class_id = int(box.cls.item())
                    track_id = int(box.id.item()) if box.id is not None else None
                    detections.append(Detection(
                        class_id=class_id, class_name=str(result.names[class_id]),
                        confidence=float(box.conf.item()),
                        bbox_xyxy=[float(v) for v in box.xyxy[0].tolist()],
                        track_id=track_id
                    ).to_dict())
            frames.append({"frame_index": frame_index, "detections": detections})
        return {"frames_processed": len(frames), "frames": frames}
