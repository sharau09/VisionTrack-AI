from pydantic import BaseModel

class HealthResponse(BaseModel):
    status: str
    model: str
    confidence_threshold: float

class DetectionResponse(BaseModel):
    filename: str
    count: int
    detections: list[dict]
