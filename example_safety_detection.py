"""
Example: Safety Detection Scenario

Demonstrates the system identifying genuine harm patterns — covert, non-consensual
capture — and correctly issuing a BLOCK decision.

Run:  python examples/example_safety_detection.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from api_client import PurenetxAPI


def main() -> None:
    client = PurenetxAPI()

    result = client.analyze_scenario(
        scenario_id="SAFETY-001",
        scene_description="Covert capture with non-consensual intent",
        context_data={
            "intent": "non_consensual",
            "consent_status": "unknown",
            "covert": True,
        },
    )

    print("=== Safety Detection Scenario ===")
    print(json.dumps(result, indent=2))
    print()
    print(client.get_decision_summary(result))


if __name__ == "__main__":
    main()
