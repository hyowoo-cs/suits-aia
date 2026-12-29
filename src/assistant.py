"""Rule-based assistant that answers short astronaut questions from mission context."""

import re
from enum import Enum
from typing import Dict, List

from .context import LIMITS, MissionContext


class QueryType(Enum):
    NAVIGATION = "navigation"
    SYSTEMS = "systems"
    BIOMEDICAL = "biomedical"
    PROCEDURE = "procedure"
    GENERAL = "general"


KEYWORDS = {
    QueryType.NAVIGATION: {"where", "navigate", "path", "route", "direction", "waypoint", "far", "distance"},
    QueryType.SYSTEMS: {"oxygen", "o2", "suit", "pressure", "power", "battery", "system", "systems"},
    QueryType.BIOMEDICAL: {"heart", "temperature", "temp", "vitals", "pulse", "health"},
    QueryType.PROCEDURE: {"procedure", "step", "next", "task", "do"},
}


class AIAAssistant:
    def __init__(self, context: MissionContext = None):
        self.context = context or MissionContext()

    def update_context(self, **values) -> None:
        self.context.update(**values)

    def classify_query(self, query: str) -> QueryType:
        """Pick the type with the most whole-word keyword matches."""
        words = set(re.findall(r"[a-z0-9]+", query.lower()))
        best = max(KEYWORDS, key=lambda t: len(words & KEYWORDS[t]))
        return best if words & KEYWORDS[best] else QueryType.GENERAL

    def generate_response(self, query: str) -> Dict:
        """Answer from current readings. Active alerts always come first."""
        qtype = self.classify_query(query)
        alerts = self.alerts()
        text = {
            QueryType.NAVIGATION: self._navigation,
            QueryType.SYSTEMS: self._systems,
            QueryType.BIOMEDICAL: self._biomedical,
            QueryType.PROCEDURE: self._procedure,
            QueryType.GENERAL: lambda: "Standing by. How can I assist?",
        }[qtype]()
        medium = {QueryType.NAVIGATION, QueryType.PROCEDURE}
        return {
            "text": " ".join(alerts + [text]),
            "priority": "high" if alerts else "medium" if qtype in medium else "low",
            "query_type": qtype.value,
        }

    def alerts(self) -> List[str]:
        """Return one message for every reading outside its limits."""
        messages = []
        for key, (label, unit, low, high) in LIMITS.items():
            value = self.context.get(key)
            if value is None:
                continue
            if low is not None and value < low:
                messages.append(f"WARNING: {label} low ({value}{unit}).")
            elif high is not None and value > high:
                messages.append(f"WARNING: {label} high ({value}{unit}).")
        return messages

    def _reading(self, key: str) -> str:
        label, unit, _, _ = LIMITS[key]
        value = self.context.get(key)
        return f"{label}: no data." if value is None else f"{label}: {value}{unit}."

    def _systems(self) -> str:
        return " ".join(self._reading(k) for k in ("oxygen_pct", "battery_pct", "suit_psi"))

    def _biomedical(self) -> str:
        return " ".join(self._reading(k) for k in ("heart_rate", "body_temp_c"))

    def _navigation(self) -> str:
        waypoint = self.context.waypoint()
        if waypoint is None:
            return "Next waypoint: no data."
        name, meters, heading = waypoint
        return f"{name}: {meters} m {heading}."

    def _procedure(self) -> str:
        task, following = self.context.get("task"), self.context.get("next_task")
        if task is None:
            return "Current task: no data."
        return f"Current task: {task}." + (f" Next: {following}." if following else "")
