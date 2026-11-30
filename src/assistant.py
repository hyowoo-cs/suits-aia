"""Core AI Assistant for SUITS AR interface."""

from typing import Dict, List, Optional
from enum import Enum

class QueryType(Enum):
    NAVIGATION = "navigation"
    SYSTEMS = "systems"
    BIOMEDICAL = "biomedical"
    PROCEDURE = "procedure"
    GENERAL = "general"

class AIAAssistant:
    def __init__(self):
        self.context = {}
        self.alerts = []
    
    def update_context(self, context: Dict):
        """Update mission context (location, vitals, task, etc.)."""
        self.context.update(context)
    
    def classify_query(self, query: str) -> QueryType:
        """Simple keyword-based classification."""
        q = query.lower()
        if any(w in q for w in ["where", "navigate", "path", "direction", "waypoint"]):
            return QueryType.NAVIGATION
        if any(w in q for w in ["oxygen", "suit", "pressure", "power", "system"]):
            return QueryType.SYSTEMS
        if any(w in q for w in ["heart", "temp", "vitals", "status", "health"]):
            return QueryType.BIOMEDICAL
        if any(w in q for w in ["how", "procedure", "step", "next"]):
            return QueryType.PROCEDURE
        return QueryType.GENERAL
    
    def generate_response(self, query: str) -> Dict:
        """Generate concise response suitable for AR display."""
        qtype = self.classify_query(query)
        
        responses = {
            QueryType.NAVIGATION: {
                "text": "Next waypoint: 45m NE. Estimated 3 min.",
                "priority": "medium",
                "display": "waypoint"
            },
            QueryType.SYSTEMS: {
                "text": "Suit pressure nominal. O2: 78%. Battery: 64%.",
                "priority": "low",
                "display": "status"
            },
            QueryType.BIOMEDICAL: {
                "text": "HR: 82 bpm. Core temp: 37.1°C. All within limits.",
                "priority": "low",
                "display": "vitals"
            },
            QueryType.PROCEDURE: {
                "text": "Current task: Sample collection. Next: Seal container.",
                "priority": "medium",
                "display": "procedure"
            },
            QueryType.GENERAL: {
                "text": "Standing by. How can I assist?",
                "priority": "low",
                "display": "general"
            }
        }
        
        response = responses.get(qtype, responses[QueryType.GENERAL])
        response["query_type"] = qtype.value
        return response
    
    def add_alert(self, message: str, priority: str = "high"):
        self.alerts.append({"message": message, "priority": priority})
