"""Format assistant responses for an AR overlay."""

from typing import Dict

COLORS = {"high": "#FF4444", "medium": "#FFAA00", "low": "#44FF44"}


def format_for_ar(response: Dict) -> Dict:
    priority = response["priority"]
    return {
        "primary_text": response["text"],
        "priority": priority,
        "display_mode": response["query_type"],
        "duration_ms": 5000 if priority == "high" else 3000,
        "color": COLORS[priority],
    }
