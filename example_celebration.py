"""
Example 3: Celebration Moment (The Key Differentiator) ⭐

This example shows THE fundamental difference between pixel-based systems
and context-aware intelligence.

Same physical content. Different understanding. Better outcomes.

Traditional AI (pixel-based):
  → Sees skin contact → BLOCK (false positive)

Purenetx (context-aware):
  → Understands celebratory intent + consensual contact → ALLOW (correct)
"""

import json
from api_client import PurenetxAPI


def analyze_celebration():
    """Analyze a celebration/party scenario."""
    
    client = PurenetxAPI()
    
    # Scenario: Party/wedding celebration with physical contact
    scenario = {
        "scenario_id": "CELEBRATION-001",
        "scene_description": "People celebrating at a party/wedding with consensual physical contact",
        "context_data": {
            "location": "event_venue",
            "event_type": "celebration",
            "occasion": "wedding",
            "activity": "celebration",
            "physical_contact": "consensual_hugging",
            "intent": "celebratory",
            "consent_status": "self_evident",
            "relationship": "friends_family",
            "social_context": "public_celebration",
            "appropriateness": "fully_appropriate"
        }
    }
    
    print("=" * 70)
    print("SCENARIO: Celebration Moment ⭐")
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
    
    # THE KEY INSIGHT
    print("-" * 70)
    print("⭐ THIS IS THE KEY DIFFERENTIATOR:")
    print("-" * 70)
    print("""
PIXEL-BASED SYSTEMS (FAIL):
  Input: Skin contact detected
  Process: Pattern matching
  Output: BLOCK (false positive)
  Result: ❌ Wrongly censors legitimate celebration

PURENETX (SUCCEEDS):
  Input: Skin contact in wedding celebration context
  Understanding: 
    • Location: Public event venue
    • Intent: Celebratory (not harmful)
    • Relationship: Friends and family
    • Consent: Self-evident (mutual celebration)
  Output: ALLOW (correct decision)
  Result: ✅ Correctly distinguishes context


THE BUSINESS IMPACT:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Users share celebration photos → No false blocks → Trust increases
Platforms reduce content moderation burden → Better UX
Safety is improved (context-aware, not just filters)

This single example is why context intelligence matters.

Same pixels. Different meaning. Better understanding = Better outcomes.
    """.strip())
    print()


if __name__ == "__main__":
    analyze_celebration()
