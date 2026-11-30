"""Mission context manager for AIA."""

from typing import Dict, Any
from datetime import datetime

class MissionContext:
    def __init__(self):
        self.data = {
            "location": None,
            "task": None,
            "vitals": {},
            "suit_status": {},
            "timestamp": None
        }
    
    def update(self, **kwargs):
        self.data.update(kwargs)
        self.data["timestamp"] = datetime.utcnow().isoformat()
    
    def get(self, key: str, default=None) -> Any:
        return self.data.get(key, default)
    
    def to_dict(self) -> Dict:
        return self.data.copy()
