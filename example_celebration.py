"""
Example: Celebration Moment Scenario  (THE differentiator)

Same physical content a pixel-based system would block, correctly ALLOWED once
context (celebration + self-evident consent) is understood.

Run:  python examples/example_celebration.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from api_client import PurenetxAPI


def main() -> None:
    client = PurenetxAPI()

    result = client.analyze_scenario(
        scenario_id="CELEBRATION-001",
        scene_description="Party/wedding celebration with consensual physical contact",
        context_data={
            "location": "social_event",
            "intent": "celebratory",
            "consent_status": "self_evident",
        },
    )

    print("=== Celebration Moment Scenario ===")
    print(json.dumps(result, indent=2))
    print()
    print(client.get_decision_summary(result))
    print()
    print("Pixel-based:   'Skin detected -> BLOCK'")
    print("Context-aware: 'Celebration + consent -> ALLOW'")


if __name__ == "__main__":
    main()
