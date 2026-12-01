from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="", env_file=".env", extra="ignore")
    VISIONTRACK_MODEL: str = "yolo11n.pt"
    VISIONTRACK_CONFIDENCE: float = 0.35
    VISIONTRACK_IOU: float = 0.50
    VISIONTRACK_DEVICE: str = "cpu"
    VISIONTRACK_TRACKER: str = "bytetrack.yaml"
    MAX_UPLOAD_MB: int = 200

@lru_cache
def get_settings() -> Settings:
    return Settings()
