"""Ask the assistant a few questions, before and after a low-oxygen reading."""

from src.assistant import AIAAssistant
from src.response import format_for_ar


def ask(aia: AIAAssistant, query: str) -> None:
    answer = format_for_ar(aia.generate_response(query))
    print(f"Q: {query}\nA: [{answer['priority']}] {answer['primary_text']}\n")


def main() -> None:
    aia = AIAAssistant()
    aia.update_context(
        position=(0, 0), waypoint=(30, 30), waypoint_name="Sample site B",
        oxygen_pct=78, battery_pct=64, suit_psi=4.0, heart_rate=82, body_temp_c=37.1,
        task="collect rock sample", next_task="seal container",
    )
    ask(aia, "Where is the next sample site?")
    ask(aia, "What's my oxygen level?")
    ask(aia, "How is my heart rate?")
    ask(aia, "What should I do next?")

    aia.update_context(oxygen_pct=18)
    ask(aia, "What should I do next?")


if __name__ == "__main__":
    main()
