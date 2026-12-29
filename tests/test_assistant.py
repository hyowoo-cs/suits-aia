import pytest

from src.assistant import AIAAssistant, QueryType
from src.context import MissionContext
from src.response import format_for_ar


@pytest.mark.parametrize("query, expected", [
    ("Where is the next sample site?", QueryType.NAVIGATION),
    ("How far is the waypoint?", QueryType.NAVIGATION),
    ("What's my oxygen level?", QueryType.SYSTEMS),
    ("How much battery power is left?", QueryType.SYSTEMS),
    ("How is my heart rate?", QueryType.BIOMEDICAL),
    ("What should I do next?", QueryType.PROCEDURE),
    ("Hello", QueryType.GENERAL),
])
def test_classification(query, expected):
    assert AIAAssistant().classify_query(query) == expected


def test_answer_uses_current_reading():
    aia = AIAAssistant(MissionContext(oxygen_pct=78))
    assert "O2: 78%" in aia.generate_response("oxygen?")["text"]
    aia.update_context(oxygen_pct=61)
    assert "O2: 61%" in aia.generate_response("oxygen?")["text"]


def test_missing_reading_is_reported_not_invented():
    assert "O2: no data" in AIAAssistant().generate_response("oxygen?")["text"]


def test_alert_comes_first_for_any_question():
    response = AIAAssistant(MissionContext(oxygen_pct=18, task="drill")).generate_response("next task?")
    assert response["text"].startswith("WARNING: O2 low (18%).")
    assert response["priority"] == "high"
    assert format_for_ar(response)["color"] == "#FF4444"


@pytest.mark.parametrize("target, heading", [((0, 10), "N"), ((10, 10), "NE"), ((10, 0), "E"), ((0, -10), "S"), ((-10, 0), "W")])
def test_waypoint_heading(target, heading):
    assert MissionContext(position=(0, 0), waypoint=target).waypoint()[2] == heading


def test_unknown_field_is_rejected():
    with pytest.raises(KeyError):
        MissionContext(oxigen=5)
