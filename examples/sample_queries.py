"""Example usage of the AIA assistant."""

from src.assistant import AIAAssistant
from src.response import format_for_ar

def main():
    aia = AIAAssistant()
    
    # Simulate mission context
    aia.update_context({
        "location": "Lunar South Pole - Site Alpha",
        "task": "Geological sample collection",
        "vitals": {"hr": 82, "temp": 37.1}
    })
    
    queries = [
        "Where is the next sample site?",
        "What's my oxygen level?",
        "How is my heart rate?",
        "What should I do next?"
    ]
    
    print("=== SUITS AIA Demo ===\n")
    for q in queries:
        raw = aia.generate_response(q)
        formatted = format_for_ar(raw)
        print(f"Q: {q}")
        print(f"A: {formatted['primary_text']}")
        print(f"   [{formatted['priority']}] {formatted['display_mode']}\n")

if __name__ == "__main__":
    main()
