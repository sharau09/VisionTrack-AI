import tempfile
from pathlib import Path
from fastapi import FastAPI, File, HTTPException, UploadFile
from visiontrack.config import get_settings
from visiontrack.core.detector import ObjectDetector

app = FastAPI(
    title="VisionTrack AI API",
    description="Object detection and multi-object tracking service",
    version="0.1.0"
)
settings = get_settings()
_detector: ObjectDetector | None = None

def get_detector() -> ObjectDetector:
    global _detector
    if _detector is None:
        _detector = ObjectDetector(
            settings.VISIONTRACK_MODEL, settings.VISIONTRACK_CONFIDENCE,
            settings.VISIONTRACK_IOU, settings.VISIONTRACK_DEVICE
        )
    return _detector

@app.get("/health")
def health():
    return {"status": "ok", "model": settings.VISIONTRACK_MODEL,
            "confidence_threshold": settings.VISIONTRACK_CONFIDENCE}

async def save_upload(file: UploadFile, allowed_suffixes: set[str]) -> Path:
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in allowed_suffixes:
        raise HTTPException(status_code=415, detail=f"Unsupported file type: {suffix}")
    limit = settings.MAX_UPLOAD_MB * 1024 * 1024
    data = await file.read(limit + 1)
    if len(data) > limit:
        raise HTTPException(status_code=413, detail="Upload exceeds configured size limit")
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp:
        temp.write(data)
        return Path(temp.name)

@app.post("/v1/detect")
async def detect(file: UploadFile = File(...)):
    path = await save_upload(file, {".jpg", ".jpeg", ".png", ".webp", ".bmp"})
    try:
        detections = get_detector().detect(path)
        return {"filename": file.filename, "count": len(detections),
                "detections": [d.to_dict() for d in detections]}
    except Exception as exc:
        raise HTTPException(status_code=422, detail=f"Inference failed: {exc}") from exc
    finally:
        path.unlink(missing_ok=True)

@app.post("/v1/track")
async def track(file: UploadFile = File(...)):
    path = await save_upload(file, {".mp4", ".avi", ".mov", ".mkv"})
    try:
        return get_detector().track_video(path, tracker=settings.VISIONTRACK_TRACKER)
    except Exception as exc:
        raise HTTPException(status_code=422, detail=f"Tracking failed: {exc}") from exc
    finally:
        path.unlink(missing_ok=True)
