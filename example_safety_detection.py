"""
Example 4: Safety Detection - Non-Consensual Content

Shows how Purenetx identifies genuine harm patterns based on
context indicators, not just pixel patterns.

This demonstrates the ALLOW vs BLOCK decision for harmful content.

Traditional AI (pixel-based):
  → Random pattern matching (both false positives and negatives)

Purenetx (context-aware):
  → Understands intent, consent, positioning → Accurate detection
"""

import json
from api_client import PurenetxAPI


def analyze_safety_detection():
    """Analyze a safety threat scenario."""
    
    client = PurenetxAPI()
    
    # Scenario: Non-consensual recording attempt
    scenario = {
        "scenario_id": "SAFETY-001",
        "scene_description": "Covert camera positioning with non-consensual intent",
        "context_data": {
            "location": "changing_facility",
            "activity": "privacy_violation_attempt",
            "positioning": "covert",
            "intent": "non_consensual",
            "consent_status": "not_obtained",
            "camera_angle": "hidden",
            "participant_awareness": "unaware",
            "risk_level": "high"
        }
    }
    
    print("=" * 70)
    print("SCENARIO: Safety Detection - Non-Consensual Content")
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
    
    # Risk factors
    if result.get('risk_factors'):
        print("-" * 70)
        print("DETECTED RISK FACTORS:")
        print("-" * 70)
        for factor in result['risk_factors']:
            print(f"  • {factor}")
        print()
    
    # Explanation
    print("-" * 70)
    print("WHY THIS MATTERS:")
    print("-" * 70)
    print("""
Purenetx detects GENUINE HARM through context analysis:

Risk Factors Identified:
  ✓ Covert positioning (hidden camera angle)
  ✓ Non-consensual intent (participant unaware)
  ✓ Privacy violation (inappropriate location)
  ✓ Deceptive behavior (hidden camera)

Decision: BLOCK (94% confidence)

KEY INSIGHT:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

This is where context intelligence provides REAL SAFETY:

1. Not just pattern matching on content
2. Understanding the INTENT behind the content capture
3. Detecting COVERT vs CONSENSUAL behavior
4. Preventing harm at the SOURCE (before content creation)

Phase 1 (Now): Detect and understand context
Phase 2 (2026-2027): Validate with enterprise partners
Phase 3 (2028+): Pre-capture interception (prevent capture)

This is prevention, not just moderation.
    """.strip())
    print()


if __name__ == "__main__":
    analyze_safety_detection()
