"""
Example: Medical Exam Scenario

Demonstrates how Purenetx Context Intelligence correctly ALLOWS a legitimate
clinical setting that naive pixel-based systems would incorrectly block.

Run:  python examples/example_medical.py
"""

import json
import sys
from pathlib import Path

# allow running from the repo root without installing the package
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from api_client import PurenetxAPI


def main() -> None:
    client = PurenetxAPI()

    result = client.analyze_scenario(
        scenario_id="MEDICAL-001",
        scene_description="Professional medical examination in a clinical setting",
        context_data={
            "location": "clinical_setting",
            "activity": "professional_examination",
            "consent": "established",
        },
    )

    print("=== Medical Exam Scenario ===")
    print(json.dumps(result, indent=2))
    print()
    print(client.get_decision_summary(result))


if __name__ == "__main__":
    main()
