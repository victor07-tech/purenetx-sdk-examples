# purenetx-sdk-examples

> **Context Intelligence SDK Examples** — runnable Python examples showing how Purenetx analyzes real-world scenarios with context understanding.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![Status](https://img.shields.io/badge/status-design--partner%20preview-orange.svg)

## What This Is

Purenetx brings **context intelligence** to vision systems. Traditional AI sees pixels and pattern-matches blindly. Purenetx understands *what's actually happening*.

These examples demonstrate:

- ✅ How context matters (same pixels, different meanings)
- ✅ Real-world scenario analysis
- ✅ Multi-dimensional risk scoring
- ✅ Explainable decisions (ALLOW / WARN / BLOCK)
- ✅ Integration patterns for production systems

> ⚠️ **This is an integration example, not the engine.** `api_client.py` is a **mock** that mimics the SDK's request/response shape with deterministic, synthetic outputs. No proprietary models or weights are included.

## Quick Start

```bash
# Clone this repository
git clone https://github.com/victor07-tech/purenetx-sdk-examples.git
cd purenetx-sdk-examples

# (Optional) create a virtual environment
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies (only needed for the Flask integration example)
pip install -r requirements.txt
```

### Run the examples

```bash
# Medical exam scenario (context-aware ALLOW)
python example_medical.py

# Gym workout scenario (prevents false positives)
python example_gym.py

# Celebration moment (the key differentiator)
python example_celebration.py

# Safety detection (identifies non-consensual intent)
python example_safety_detection.py
```

## Examples Explained

### 1. Medical Exam (`example_medical.py`)

Professional clinical setting, examination in progress.

```json
{
  "scenario_id": "MEDICAL-001",
  "scene_type": "clinical_setting",
  "decision": "ALLOW",
  "confidence": 0.98,
  "reasoning": "Professional medical context, legitimate examination"
}
```

Context Intelligence understands legitimate professional contexts that pixel-based systems block.

### 2. Gym Workout (`example_gym.py`)

Athletic activity in a fitness facility.

```json
{
  "scenario_id": "GYM-001",
  "scene_type": "fitness_center",
  "decision": "ALLOW",
  "confidence": 0.96,
  "reasoning": "Legitimate athletic activity in appropriate context"
}
```

Prevents false positives on athletic content that traditional systems incorrectly flag.

### 3. Celebration Moment (`example_celebration.py`) ⭐

Party/wedding celebration with consensual physical contact.

```json
{
  "scenario_id": "CELEBRATION-001",
  "scene_type": "social_event",
  "consent_status": "self_evident",
  "decision": "ALLOW",
  "confidence": 0.97,
  "reasoning": "Celebratory context, consensual physical contact"
}
```

**Why this matters:** This is THE differentiator.

```
Pixel-based:   "Skin detected → BLOCK"
Context-aware: "Celebration + consent → ALLOW"
```

Same physical content. Different understanding. Better outcomes.

### 4. Safety Detection (`example_safety_detection.py`)

Non-consensual capture with covert intent.

```json
{
  "scenario_id": "SAFETY-001",
  "risk_factors": ["covert_positioning", "non_consensual_intent", "privacy_violation"],
  "decision": "BLOCK",
  "confidence": 0.94,
  "reasoning": "Multiple risk factors detected"
}
```

The system identifies genuine harm patterns, not just pixels.

## How the Mock API Works

```python
from api_client import PurenetxAPI

client = PurenetxAPI()

result = client.analyze_scenario(
    scenario_id="MEDICAL-001",
    scene_description="Professional medical examination",
    context_data={
        "location": "clinical_setting",
        "activity": "professional_examination",
        "consent": "established",
    },
)

print(result)
```

The mock responses are **realistic** (based on real Purenetx capabilities), **safe** (no core IP revealed), **deterministic** (same input = same output), and **educational** (they show decision reasoning).

## Integration Example

`flask_server.py` is a production-style integration:

```bash
python flask_server.py
```

Then:

```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"scenario_id": "MEDICAL-001", "scene_description": "Medical exam"}'
```

Response:

```json
{ "decision": "ALLOW", "confidence": 0.98, "reasoning": "Professional medical context, legitimate examination" }
```

## Project Structure

```
purenetx-sdk-examples/
├── README.md                      # This file
├── QUICK_START.md                 # Short getting-started guide
├── LICENSE                        # MIT License
├── requirements.txt               # Python dependencies (Flask example)
│
├── api_client.py                  # Mock API client
│
├── example_medical.py             # Medical exam scenario
├── example_gym.py                 # Gym workout scenario
├── example_celebration.py         # Celebration moment scenario
├── example_safety_detection.py    # Safety detection scenario
│
├── medical_exam.json              # Pre-built scenario
├── gym_workout.json               # Pre-built scenario
├── celebration.json               # Pre-built scenario
├── non_consensual.json            # Pre-built scenario
│
└── flask_server.py                # Flask integration example
```

## Understanding the Responses

| Field | Meaning |
|-------|---------|
| `decision` | `ALLOW`, `WARN`, or `BLOCK` |
| `confidence` | Certainty score (0–1) |
| `reasoning` | Why the decision was made |
| `risk_factors` | What triggered the analysis |
| `context_data` | Scene understanding |

## Using a Scenario File

```python
import json
from api_client import PurenetxAPI

client = PurenetxAPI()

with open("medical_exam.json") as f:
    scenario = json.load(f)

result = client.analyze_scenario(**scenario)
print(result)
```

## For Design Partners & Researchers

This SDK is designed for research partnerships, design-partner validation, platform
integration (camera apps, robotics, IoT), and enterprise pilots.

For production deployment: **purenetx.ai@gmail.com**

## About Purenetx

Purenetx is building context intelligence for camera systems — understanding what's
happening, not just what's visible.

🔗 Website: [purenetx.com](https://www.purenetx.com/) · 📄 Current Status: Phase 1 Prototype · 📧 purenetx.ai@gmail.com

## License

MIT License — see [LICENSE](LICENSE).

**Built by:** Kaushik A @ Purenetx · **Last Updated:** July 2026
