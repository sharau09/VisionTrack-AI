from dataclasses import dataclass
from typing import Iterable

@dataclass(frozen=True)
class Zone:
    name: str
    polygon: list[tuple[float, float]]

def point_in_polygon(point: tuple[float, float], polygon: Iterable[tuple[float, float]]) -> bool:
    x, y = point
    vertices = list(polygon)
    inside = False
    if len(vertices) < 3:
        return False
    j = len(vertices) - 1
    for i in range(len(vertices)):
        xi, yi = vertices[i]
        xj, yj = vertices[j]
        intersects = ((yi > y) != (yj > y)) and (
            x < (xj - xi) * (y - yi) / ((yj - yi) or 1e-12) + xi
        )
        if intersects:
            inside = not inside
        j = i
    return inside

class ZoneEventEngine:
    """Emits events from temporary tracker IDs; IDs are not permanent asset identities."""
    def __init__(self, zones: list[Zone]):
        self.zones = zones
        self.previous: dict[tuple[int, str], bool] = {}

    def update(self, track_id: int, center: tuple[float, float], frame_index: int) -> list[dict]:
        events = []
        for zone in self.zones:
            key = (track_id, zone.name)
            current = point_in_polygon(center, zone.polygon)
            previous = self.previous.get(key, False)
            if current != previous:
                events.append({
                    "event_type": "zone_enter" if current else "zone_exit",
                    "track_id": track_id, "zone": zone.name,
                    "frame_index": frame_index, "center": list(center)
                })
            self.previous[key] = current
        return events
