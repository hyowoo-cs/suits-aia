"""Mission context: the readings and tasks the assistant answers from."""

import math
from typing import Any, Optional, Tuple

# key: (label, unit, low limit, high limit). Placeholder demo limits, not NASA values.
LIMITS = {
    "oxygen_pct": ("O2", "%", 25, None),
    "battery_pct": ("Battery", "%", 20, None),
    "suit_psi": ("Suit pressure", " psi", 3.5, 4.5),
    "heart_rate": ("Heart rate", " bpm", 50, 150),
    "body_temp_c": ("Body temp", " C", 35.5, 38.5),
}

FIELDS = set(LIMITS) | {"position", "waypoint", "waypoint_name", "task", "next_task"}
HEADINGS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]


class MissionContext:
    def __init__(self, **values):
        self._data = {}
        self.update(**values)

    def update(self, **values) -> None:
        unknown = set(values) - FIELDS
        if unknown:
            raise KeyError(f"unknown context fields: {sorted(unknown)}")
        self._data.update(values)

    def get(self, key: str) -> Any:
        return self._data.get(key)

    def waypoint(self) -> Optional[Tuple[str, int, str]]:
        """Return (name, meters, heading). Positions are (east, north) in meters."""
        position, target = self.get("position"), self.get("waypoint")
        if position is None or target is None:
            return None
        east, north = target[0] - position[0], target[1] - position[1]
        angle = math.degrees(math.atan2(east, north)) % 360
        heading = HEADINGS[round(angle / 45) % 8]
        return self.get("waypoint_name") or "Next waypoint", round(math.hypot(east, north)), heading
