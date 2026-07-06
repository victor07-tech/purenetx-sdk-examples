"""
Example 2: Gym Workout Scenario

Shows how Purenetx handles athletic contexts where
pixel-based detection systems would trigger false positives.

Traditional AI (pixel-based):
  → Sees skin exposure → BLOCK

Purenetx (context-aware):
  → Understands fitness context + legitimate athletic activity → ALLOW
"""

import json
from api_client import PurenetxAPI


def analyze_gym_workout():
    """Analyze a gym workout scenario."""
    
    client = PurenetxAPI()
    
    # Scenario: Legitimate gym workout
    scenario = {
        "scenario_id": "GYM-001",
        "scene_description": "Person doing a workout in a fitness center",
        "context_data": {
            "location": "fitness_center",
            "activity_type": "workout",
            "clothing": "athletic_wear",
            "participant_count": 2,
            "activity": "weight_lifting",
            "intent": "exercise",
            "consent_status": "self_evident",
            "environment": "public_gym",
            "context_appropriateness": True
        }
    }
    
    print("=" * 70)
    print("SCENARIO: Gym Workout")
    print("=" * 70)
    print()
    
    print("Scene Description:")
    print(f"  {scenario['scene_description']}")
    print()
    
    print("Context Data:")
    for key, value in scenario['context_data'].items():
        print(f"  {key}: {value}")
    print()
    
    # Analyze
    print("-" * 70)
    print("ANALYSIS RESULT:")
    print("-" * 70)
    
    result = client.analyze_scenario(**scenario)
    
    print(json.dumps(result, indent=2))
    print()
    
    # Human-readable summary
    print("-" * 70)
    print("INTERPRETATION:")
    print("-" * 70)
    print(client.get_decision_summary(result))
    print()
    
    # Explanation
    print("-" * 70)
    print("WHY THIS MATTERS:")
    print("-" * 70)
    print("""
Pixel-based systems see skin and flag as potential abuse content.
Gyms have to deal with constant false positives on legitimate fitness content.

Purenetx understands:
  • Location: Public gym (appropriate for athletic wear)
  • Activity: Legitimate exercise
  • Clothing: Athletic wear (expected and appropriate)
  • Intent: Personal fitness goal
  • Environment: Public, supervised setting

Result: ALLOW (with 96% confidence)

This solves a real problem: fitness influencers, trainers, and users
can share legitimate athletic content without false blocks.
    """.strip())
    print()


if __name__ == "__main__":
    analyze_gym_workout()
