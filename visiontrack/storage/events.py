from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Any

@dataclass
class AssetEvent:
    event_type: str
    track_id: int
    zone: str
    frame_index: int
    camera_id: str = "camera-01"
    timestamp: str | None = None
    metadata: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["timestamp"] = self.timestamp or datetime.now(timezone.utc).isoformat()
        return data

class InMemoryEventStore:
    """Development adapter. Replace with a transactional database repository for production."""
    def __init__(self):
        self._events: list[dict[str, Any]] = []

    def append(self, event: AssetEvent) -> dict[str, Any]:
        item = event.to_dict()
        self._events.append(item)
        return item

    def list_events(self, limit: int = 100) -> list[dict[str, Any]]:
        return self._events[-limit:]
