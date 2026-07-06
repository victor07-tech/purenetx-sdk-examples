"""
Example: Gym Workout Scenario

Demonstrates how Context Intelligence prevents false positives on legitimate
athletic activity that traditional systems incorrectly flag.

Run:  python examples/example_gym.py
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from api_client import PurenetxAPI


def main() -> None:
    client = PurenetxAPI()

    result = client.analyze_scenario(
        scenario_id="GYM-001",
        scene_description="Athletic workout in a fitness facility",
        context_data={
            "location": "fitness_center",
            "activity": "workout",
            "consent_status": "self_evident",
        },
    )

    print("=== Gym Workout Scenario ===")
    print(json.dumps(result, indent=2))
    print()
    print(client.get_decision_summary(result))


if __name__ == "__main__":
    main()
