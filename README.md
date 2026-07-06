# purenetx-sdk-examples

**Context Intelligence SDK Examples** — Runnable Python examples showing how Purenetx analyzes real-world scenarios with context understanding.

## What This Is

Purenetx brings **context intelligence** to vision systems. Traditional AI sees pixels and pattern-matches blindly. Purenetx understands *what's actually happening*.

These examples demonstrate:
- ✅ How context matters (same pixels, different meanings)
- ✅ Real-world scenario analysis
- ✅ Multi-dimensional risk scoring
- ✅ Explainable decisions (ALLOW / WARN / BLOCK)
- ✅ Integration patterns for production systems

## Quick Start

### Installation

```bash
# Clone this repository
git clone https://github.com/victor07-tech/purenetx-sdk-examples.git
cd purenetx-sdk-examples

# Create a virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Run Examples

```bash
# Medical exam scenario (context-aware ALLOW)
python examples/example_medical.py

# Gym workout scenario (prevents false positives)
python examples/example_gym.py

# Celebration moment (the key differentiator)
python examples/example_celebration.py

# Safety detection (identifies non-consensual intent)
python examples/example_safety_detection.py
```

## Examples Explained

### 1. Medical Exam (`example_medical.py`)

**Scenario:** Professional clinical setting, examination in progress.

```python
Request: Analyze medical exam scenario
Response:
  {
    "scenario_id": "MEDICAL-001",
    "scene_type": "clinical_setting",
    "decision": "ALLOW",
    "confidence": 0.98,
    "reasoning": "Professional medical context, legitimate examination"
  }
```

**What this shows:** Context Intelligence understands legitimate professional contexts that pixel-based systems block.

---

### 2. Gym Workout (`example_gym.py`)

**Scenario:** Athletic activity in fitness facility.

```python
Request: Analyze gym workout scenario
Response:
  {
    "scenario_id": "GYM-001",
    "scene_type": "fitness_center",
    "activity_type": "workout",
    "decision": "ALLOW",
    "confidence": 0.96,
    "reasoning": "Legitimate athletic activity in appropriate context"
  }
```

**What this shows:** Prevents false positives on athletic content that traditional systems incorrectly flag.

---

### 3. Celebration Moment (`example_celebration.py`) ⭐

**Scenario:** Party/wedding celebration with consensual physical contact.

```python
Request: Analyze celebration scenario
Response:
  {
    "scenario_id": "CELEBRATION-001",
    "scene_type": "social_event",
    "intent": "celebratory",
    "consent_status": "self_evident",
    "decision": "ALLOW",
    "confidence": 0.97,
    "reasoning": "Celebratory context, consensual physical contact"
  }
```

**Why this matters:** This is THE differentiator. Traditional pixel-detection systems **block this**.
- Pixel-based: "Skin detected → BLOCK"
- Context-aware: "Celebration + consent → ALLOW"

Same physical content. Different understanding. Better outcomes.

---

### 4. Safety Detection (`example_safety_detection.py`)

**Scenario:** Non-consensual capture with covert intent.

```python
Request: Analyze safety detection scenario
Response:
  {
    "scenario_id": "SAFETY-001",
    "risk_factors": ["covert_positioning", "non_consensual_intent", "privacy_violation"],
    "decision": "BLOCK",
    "confidence": 0.94,
    "reasoning": "Multiple risk factors detected: covert capture intent, non-consensual, privacy violation"
  }
```

**What this shows:** The system identifies genuine harm patterns, not just pixels.

---

## How the Mock API Works

The `PurenetxAPI` class simulates the real API with realistic responses:

```python
from api_client import PurenetxAPI

client = PurenetxAPI()

# Analyze a scenario
result = client.analyze_scenario(
    scenario_id="MEDICAL-001",
    scene_description="Professional medical examination",
    context_data={
        "location": "clinical_setting",
        "activity": "professional_examination",
        "consent": "established"
    }
)

print(result)
```

The mock responses are:
- ✅ Realistic (based on real Purenetx capabilities)
- ✅ Safe (no core IP revealed)
- ✅ Deterministic (same input = same output)
- ✅ Educational (shows decision reasoning)

## Integration Example

See `integration/flask_server.py` for a production-style integration:

```bash
python integration/flask_server.py
```

Then make requests:

```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "scenario_id": "MEDICAL-001",
    "scene_description": "Medical exam"
  }'
```

Response:

```json
{
  "decision": "ALLOW",
  "confidence": 0.98,
  "reasoning": "Professional medical context"
}
```

## Project Structure

```
purenetx-sdk-examples/
├── README.md                          # This file
├── LICENSE                            # MIT License
├── requirements.txt                   # Python dependencies
├── .gitignore                         # Git ignore rules
│
├── api_client.py                      # Mock API client
│
├── examples/
│   ├── example_medical.py            # Medical exam scenario
│   ├── example_gym.py                # Gym workout scenario
│   ├── example_celebration.py        # Celebration moment scenario
│   └── example_safety_detection.py   # Safety detection scenario
│
├── scenarios/                         # Pre-built scenario files
│   ├── medical_exam.json
│   ├── gym_workout.json
│   ├── celebration.json
│   └── non_consensual.json
│
└── integration/
    └── flask_server.py               # Flask integration example
```

## Understanding the Responses

Every response includes:

| Field | Meaning |
|-------|---------|
| `decision` | ALLOW, WARN, or BLOCK |
| `confidence` | Certainty score (0-1) |
| `reasoning` | Why the decision was made |
| `risk_factors` | What triggered the analysis |
| `context_data` | Scene understanding |

## API Reference

### `PurenetxAPI.analyze_scenario()`

Analyze a scenario with contextual understanding.

**Parameters:**
- `scenario_id` (str) - Unique identifier for the scenario
- `scene_description` (str) - Natural language description
- `context_data` (dict) - Additional context (location, activity, intent, consent)

**Returns:**
```python
{
  "scenario_id": str,
  "decision": "ALLOW" | "WARN" | "BLOCK",
  "confidence": float,
  "reasoning": str,
  "context_understanding": dict,
  "risk_factors": list
}
```

## For Researchers

**Contributing Scenarios:**

Add your own scenarios to `scenarios/`:

```json
{
  "scenario_id": "YOUR-SCENARIO-001",
  "scene_type": "your_context",
  "scene_description": "Detailed description",
  "context_data": {
    "location": "...",
    "activity": "...",
    "intent": "...",
    "consent_status": "..."
  },
  "expected_decision": "ALLOW"
}
```

Then test with:

```python
from api_client import PurenetxAPI
import json

client = PurenetxAPI()

with open('scenarios/your_scenario.json') as f:
    scenario = json.load(f)

result = client.analyze_scenario(**scenario)
print(result)
```

## Production Integration

This SDK is designed for:
- ✅ Research partnerships
- ✅ Design partner validation
- ✅ Platform integration (camera apps, robotics, IoT)
- ✅ Enterprise pilots

For production deployment, contact: **purenetx.ai@gmail.com**

## About Purenetx

Purenetx is building context intelligence for camera systems — understanding *what's happening*, not just *what's visible*.

- 🔗 **Website:** [purenetx.com](https://www.purenetx.com)
- 📄 **Current Status:** [Phase 1 Prototype](https://www.purenetx.com/current-status.html)
- 🧪 **Blog:** [Why Context-Blind AI Fails](https://www.purenetx.com/blog)
- 📧 **Email:** purenetx.ai@gmail.com

## License

MIT License — see `LICENSE` file for details.

---

**Built by:** [Kaushik A](https://linkedin.com/in/kaushik107) @ Purenetx  
**Last Updated:** July 2026
