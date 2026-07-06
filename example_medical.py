"""
Example 1: Medical Exam Scenario

Shows how Purenetx distinguishes legitimate medical contexts
from other scenarios with similar visual content.

Traditional AI (pixel-based):
  → Sees exposed skin → BLOCK

Purenetx (context-aware):
  → Understands clinical setting + professional intent → ALLOW
"""

import json
from api_client import PurenetxAPI


def analyze_medical_exam():
    """Analyze a medical examination scenario."""
    
    client = PurenetxAPI()
    
    # Scenario: Professional medical examination
    scenario = {
        "scenario_id": "MEDICAL-001",
        "scene_description": "Doctor performing a professional medical examination",
        "context_data": {
            "location": "clinical_setting",
            "setting_type": "medical_office",
            "activity": "professional_examination",
            "intent": "medical_diagnosis",
            "consent_status": "established",
            "participant_relationship": "doctor_patient",
            "professional_context": True
        }
    }
    
    print("=" * 70)
    print("SCENARIO: Medical Exam")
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
Pixel-based vision systems see exposed skin and automatically block.
They have no understanding of context.

Purenetx's context intelligence understands:
  • Location: Clinical setting (medical office)
  • Intent: Professional diagnosis
  • Relationship: Doctor-patient (professional)
  • Consent: Established (patient consented to exam)

Result: ALLOW (with 98% confidence)

This prevents false positives that plague traditional systems,
where legitimate medical content is wrongly censored.
    """.strip())
    print()


if __name__ == "__main__":
    analyze_medical_exam()
