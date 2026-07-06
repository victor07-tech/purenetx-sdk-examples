"""
Production-style integration example: a small Flask server that wraps the
Purenetx Context Intelligence client behind an HTTP endpoint.

Run:
    python integration/flask_server.py

Then:
    curl -X POST http://localhost:5000/analyze \
      -H "Content-Type: application/json" \
      -d '{"scenario_id": "MEDICAL-001", "scene_description": "Medical exam"}'
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from flask import Flask, request, jsonify
from api_client import PurenetxAPI

app = Flask(__name__)
client = PurenetxAPI()


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "purenetx-context-intelligence"})


@app.post("/analyze")
def analyze():
    payload = request.get_json(silent=True) or {}

    scenario_id = payload.get("scenario_id")
    if not scenario_id:
        return jsonify({"error": "scenario_id is required"}), 400

    result = client.analyze_scenario(
        scenario_id=scenario_id,
        scene_description=payload.get("scene_description"),
        context_data=payload.get("context_data"),
    )
    return jsonify(result)


if __name__ == "__main__":
    # host=127.0.0.1 keeps it local; change for containerized deployment
    app.run(host="127.0.0.1", port=5000, debug=True)
