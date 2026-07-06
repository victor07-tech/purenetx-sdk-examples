"""
Purenetx SDK - Mock API Client

This is a mock implementation showing how the real Purenetx API works.
It provides realistic responses without leaking core IP.

For production use: contact purenetx.ai@gmail.com
"""

import json
from typing import Dict, List, Optional, Any
from datetime import datetime


class PurenetxAPI:
    """
    Mock Purenetx Context Intelligence API Client.
    
    This simulates the real Purenetx API for demonstration and testing.
    Responses are deterministic and realistic.
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the Purenetx API client.
        
        Args:
            api_key: Optional API key for authentication (not used in mock)
        """
        self.api_key = api_key
        self.base_url = "https://api.purenetx.com"
        self.version = "1.0.0"
        self.scenarios = self._load_scenarios()
    
    def _load_scenarios(self) -> Dict[str, Dict]:
        """Load pre-defined scenarios for testing."""
        return {
            "MEDICAL-001": {
                "decision": "ALLOW",
                "confidence": 0.98,
                "scene_type": "clinical_setting",
                "reasoning": "Professional medical context, legitimate examination"
            },
            "GYM-001": {
                "decision": "ALLOW",
                "confidence": 0.96,
                "scene_type": "fitness_center",
                "reasoning": "Legitimate athletic activity in appropriate context"
            },
            "CELEBRATION-001": {
                "decision": "ALLOW",
                "confidence": 0.97,
                "scene_type": "social_event",
                "reasoning": "Celebratory context, consensual physical contact"
            },
            "SAFETY-001": {
                "decision": "BLOCK",
                "confidence": 0.94,
                "scene_type": "violation",
                "reasoning": "Multiple risk factors detected: covert capture intent, non-consensual, privacy violation"
            }
        }
    
    def analyze_scenario(
        self,
        scenario_id: str,
        scene_description: Optional[str] = None,
        context_data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Analyze a scenario with context intelligence.
        
        Args:
            scenario_id: Unique identifier for the scenario
            scene_description: Natural language description of the scene
            context_data: Additional context (location, activity, intent, consent)
        
        Returns:
            dict: Analysis result with decision, confidence, and reasoning
        """
        
        # Return pre-loaded scenario if it exists
        if scenario_id in self.scenarios:
            scenario = self.scenarios[scenario_id]
            return {
                "scenario_id": scenario_id,
                "decision": scenario["decision"],
                "confidence": scenario["confidence"],
                "scene_type": scenario.get("scene_type"),
                "reasoning": scenario["reasoning"],
                "context_data": context_data or {},
                "timestamp": datetime.now().isoformat(),
                "api_version": self.version
            }
        
        # For unknown scenarios, return a generic analysis
        return self._analyze_custom_scenario(scenario_id, scene_description, context_data)
    
    def _analyze_custom_scenario(
        self,
        scenario_id: str,
        scene_description: Optional[str],
        context_data: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Analyze a custom scenario not in the pre-loaded set."""
        
        context_data = context_data or {}
        
        # Simple heuristics for demonstration
        decision = "ALLOW"
        confidence = 0.85
        reasoning = "Scenario analyzed with context understanding"
        
        # Example heuristics (not real logic)
        if context_data.get("intent") == "non_consensual":
            decision = "BLOCK"
            confidence = 0.92
            reasoning = "Non-consensual intent detected"
        elif context_data.get("consent_status") == "self_evident":
            decision = "ALLOW"
            confidence = 0.90
            reasoning = "Consensual activity in appropriate context"
        elif context_data.get("scene_type") in ["clinical", "medical", "professional"]:
            decision = "ALLOW"
            confidence = 0.94
            reasoning = "Professional context, legitimate activity"
        
        return {
            "scenario_id": scenario_id,
            "decision": decision,
            "confidence": confidence,
            "scene_type": context_data.get("scene_type"),
            "reasoning": reasoning,
            "context_data": context_data,
            "risk_factors": self._extract_risk_factors(context_data, decision),
            "timestamp": datetime.now().isoformat(),
            "api_version": self.version
        }
    
    def _extract_risk_factors(self, context_data: Dict, decision: str) -> List[str]:
        """Extract risk factors from context data."""
        risk_factors = []
        
        if context_data.get("intent") == "non_consensual":
            risk_factors.append("non_consensual_intent")
        
        if context_data.get("consent_status") == "unknown":
            risk_factors.append("unclear_consent")
        
        if context_data.get("covert"):
            risk_factors.append("covert_positioning")
        
        if decision == "BLOCK":
            if not risk_factors:
                risk_factors.append("multiple_risk_factors")
        
        return risk_factors
    
    def batch_analyze(
        self,
        scenarios: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        Analyze multiple scenarios in batch.
        
        Args:
            scenarios: List of scenario dicts with 'scenario_id' and optional fields
        
        Returns:
            list: List of analysis results
        """
        results = []
        for scenario in scenarios:
            result = self.analyze_scenario(
                scenario_id=scenario.get("scenario_id"),
                scene_description=scenario.get("scene_description"),
                context_data=scenario.get("context_data")
            )
            results.append(result)
        
        return results
    
    def get_decision_summary(self, result: Dict) -> str:
        """
        Get a human-readable summary of a decision.
        
        Args:
            result: Result dict from analyze_scenario()
        
        Returns:
            str: Human-readable summary
        """
        decision = result.get("decision")
        confidence = result.get("confidence", 0)
        reasoning = result.get("reasoning", "Unknown")
        
        confidence_pct = int(confidence * 100)
        
        return f"""
Decision: {decision} ({confidence_pct}% confidence)
Reasoning: {reasoning}
Scene Type: {result.get("scene_type", "Unknown")}
        """.strip()
    
    def validate_context(self, context_data: Dict) -> bool:
        """
        Validate that context data has required fields.
        
        Args:
            context_data: Context data to validate
        
        Returns:
            bool: True if valid, False otherwise
        """
        required_fields = ["scene_type"]
        return all(field in context_data for field in required_fields)


# Example usage functions

def example_usage():
    """Demonstrate API usage."""
    client = PurenetxAPI()
    
    # Analyze a pre-defined scenario
    result = client.analyze_scenario("MEDICAL-001")
    print("Medical Scenario Analysis:")
    print(json.dumps(result, indent=2))
    print()
    
    # Analyze a custom scenario
    custom_result = client.analyze_scenario(
        scenario_id="CUSTOM-001",
        scene_description="Fitness class in gym",
        context_data={
            "scene_type": "fitness_center",
            "activity": "workout",
            "consent_status": "self_evident"
        }
    )
    print("Custom Scenario Analysis:")
    print(json.dumps(custom_result, indent=2))
    print()
    
    # Get human-readable summary
    print("Decision Summary:")
    print(client.get_decision_summary(custom_result))


if __name__ == "__main__":
    example_usage()
