"""Response formatting for AR display."""

from typing import Dict

def format_for_ar(response: Dict) -> Dict:
    """Format AIA response for AR headset overlay."""
    return {
        "primary_text": response.get("text", ""),
        "priority": response.get("priority", "low"),
        "display_mode": response.get("display", "general"),
        "duration_ms": 5000 if response.get("priority") == "high" else 3000,
        "color": {
            "high": "#FF4444",
            "medium": "#FFAA00",
            "low": "#44FF44"
        }.get(response.get("priority", "low"), "#FFFFFF")
    }
