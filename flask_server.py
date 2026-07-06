"""
Flask Integration Example

This demonstrates how to integrate the Purenetx SDK into a production application.

Usage:
  python flask_server.py
  
Then make requests:
  curl -X POST http://localhost:5000/analyze \
    -H "Content-Type: application/json" \
    -d '{
      "scenario_id": "CUSTOM-001",
      "scene_description": "Medical exam",
      "context_data": {"location": "clinical_setting"}
    }'
"""

from flask import Flask, request, jsonify
import json
from typing import Dict, Any
import sys
import os

# Add parent directory to path to import api_client
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_client import PurenetxAPI


app = Flask(__name__)
client = PurenetxAPI()


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        "status": "healthy",
        "service": "Purenetx SDK Server",
        "version": "1.0.0"
    })


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Analyze a scenario.
    
    Request JSON:
    {
        "scenario_id": "SCENARIO-001",
        "scene_description": "Description of the scene",
        "context_data": {
            "location": "...",
            "activity": "...",
            ...
        }
    }
    
    Response:
    {
        "scenario_id": "SCENARIO-001",
        "decision": "ALLOW|WARN|BLOCK",
        "confidence": 0.95,
        "reasoning": "...",
        ...
    }
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or 'scenario_id' not in data:
            return jsonify({
                "error": "Missing required field: scenario_id"
            }), 400
        
        # Extract parameters
        scenario_id = data.get('scenario_id')
        scene_description = data.get('scene_description')
        context_data = data.get('context_data', {})
        
        # Validate context data
        if context_data and not isinstance(context_data, dict):
            return jsonify({
                "error": "context_data must be a JSON object"
            }), 400
        
        # Analyze scenario
        result = client.analyze_scenario(
            scenario_id=scenario_id,
            scene_description=scene_description,
            context_data=context_data
        )
        
        return jsonify(result), 200
    
    except Exception as e:
        return jsonify({
            "error": f"Analysis failed: {str(e)}"
        }), 500


@app.route('/batch-analyze', methods=['POST'])
def batch_analyze():
    """
    Analyze multiple scenarios in batch.
    
    Request JSON:
    {
        "scenarios": [
            {
                "scenario_id": "SCENARIO-001",
                "scene_description": "...",
                "context_data": {...}
            },
            ...
        ]
    }
    
    Response:
    {
        "results": [...],
        "count": 3
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'scenarios' not in data:
            return jsonify({
                "error": "Missing required field: scenarios"
            }), 400
        
        scenarios = data.get('scenarios')
        
        if not isinstance(scenarios, list):
            return jsonify({
                "error": "scenarios must be a list"
            }), 400
        
        if len(scenarios) > 100:
            return jsonify({
                "error": "Maximum 100 scenarios per request"
            }), 400
        
        # Analyze all scenarios
        results = client.batch_analyze(scenarios)
        
        return jsonify({
            "results": results,
            "count": len(results)
        }), 200
    
    except Exception as e:
        return jsonify({
            "error": f"Batch analysis failed: {str(e)}"
        }), 500


@app.route('/scenarios', methods=['GET'])
def get_scenarios():
    """Get available pre-defined scenarios for testing."""
    return jsonify({
        "available_scenarios": [
            {
                "scenario_id": "MEDICAL-001",
                "description": "Professional medical examination",
                "expected_decision": "ALLOW"
            },
            {
                "scenario_id": "GYM-001",
                "description": "Legitimate gym workout",
                "expected_decision": "ALLOW"
            },
            {
                "scenario_id": "CELEBRATION-001",
                "description": "Celebration/party with consensual contact",
                "expected_decision": "ALLOW"
            },
            {
                "scenario_id": "SAFETY-001",
                "description": "Non-consensual content detection",
                "expected_decision": "BLOCK"
            }
        ]
    }), 200


@app.route('/docs', methods=['GET'])
def docs():
    """API documentation."""
    return jsonify({
        "service": "Purenetx Context Intelligence SDK",
        "version": "1.0.0",
        "endpoints": {
            "/health": {
                "method": "GET",
                "description": "Health check"
            },
            "/analyze": {
                "method": "POST",
                "description": "Analyze a single scenario",
                "required_fields": ["scenario_id"],
                "optional_fields": ["scene_description", "context_data"]
            },
            "/batch-analyze": {
                "method": "POST",
                "description": "Analyze multiple scenarios",
                "required_fields": ["scenarios"],
                "max_scenarios": 100
            },
            "/scenarios": {
                "method": "GET",
                "description": "Get available test scenarios"
            },
            "/docs": {
                "method": "GET",
                "description": "API documentation"
            }
        },
        "example_request": {
            "endpoint": "POST /analyze",
            "body": {
                "scenario_id": "MEDICAL-001",
                "scene_description": "Medical examination",
                "context_data": {
                    "location": "clinical_setting",
                    "activity": "professional_examination",
                    "consent_status": "established"
                }
            }
        },
        "contact": "purenetx.ai@gmail.com",
        "docs": "https://www.purenetx.com"
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        "error": "Endpoint not found",
        "available_endpoints": ["/health", "/analyze", "/batch-analyze", "/scenarios", "/docs"]
    }), 404


@app.errorhandler(405)
def method_not_allowed(error):
    """Handle 405 errors."""
    return jsonify({
        "error": "Method not allowed"
    }), 405


if __name__ == '__main__':
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║   Purenetx Context Intelligence SDK - Flask Server     ║
    ║                                                        ║
    ║   Running on: http://localhost:5000                   ║
    ║   Health check: GET /health                           ║
    ║   API docs: GET /docs                                 ║
    ║                                                        ║
    ║   Example request:                                    ║
    ║   curl -X POST http://localhost:5000/analyze \\       ║
    ║     -H "Content-Type: application/json" \\            ║
    ║     -d '{                                             ║
    ║       "scenario_id": "MEDICAL-001",                  ║
    ║       "scene_description": "Medical exam",            ║
    ║       "context_data": {                               ║
    ║         "location": "clinical_setting"                ║
    ║       }                                               ║
    ║     }'                                                ║
    ║                                                        ║
    ║   Press Ctrl+C to stop                                ║
    ╚════════════════════════════════════════════════════════╝
    """)
    
    app.run(
        host='localhost',
        port=5000,
        debug=True,
        use_reloader=False
    )
