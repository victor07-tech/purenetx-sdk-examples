# purenetx-sdk-examples

> **Context Intelligence SDK Examples** — Runnable Python examples showing how Purenetx analyzes real-world scenarios with context understanding.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![Status](https://img.shields.io/badge/status-design--partner%20preview-orange.svg)
[![Context Intelligence](https://img.shields.io/badge/Focus-Context%20Intelligence-blue.svg)](https://www.purenetx.com/)
[![Research Grade](https://img.shields.io/badge/Format-Research%20Grade-green.svg)]()
[![CKB Status](https://img.shields.io/badge/CKB-55%2B%20Scenarios-brightgreen.svg)]()

## What This Is

Purenetx brings **context intelligence** to vision systems. Traditional AI sees pixels and pattern-matches blindly. Purenetx understands *what's actually happening*.

These examples demonstrate:

- ✅ How context matters (same pixels, different meanings)
- ✅ Real-world scenario analysis
- ✅ Multi-dimensional risk scoring
- ✅ Explainable decisions (ALLOW / WARN / BLOCK)
- ✅ Integration patterns for production systems

> ⚠️ **This is an integration example, not the engine.** `api_client.py` is a **mock** that mimics the SDK's request/response shape with deterministic, synthetic outputs. No proprietary models or weights are included.

---

## Current Progress

**Context Knowledge Base (CKB):** 55+ professionally-structured scenarios

Categories & Coverage:
- **Medical scenarios (10):** clinical exams, diagnostics, healthcare procedures
- **Fitness scenarios (10):** gyms, athletic training, sports, wellness
- **Celebration scenarios (10):** consensual gatherings, milestones, events
- **Intimate scenarios (11):** relationships, families, parental care
- **Safety/Harm Detection (10):** non-consensual capture, coercion, exploitation

**Data Structure:** Each scenario includes 13 analytical dimensions
- Scene context, activity context, relationship context
- Privacy context, vulnerability assessment, consent visibility
- Platform context, risk indicators
- Ground truth decision (ALLOW / WARN / BLOCK / REQUIRE_CONFIRMATION)
- Reasoning with confidence scores (0.79-0.94)

**View the full CKB:** [Purenetx Context Knowledge Base Spreadsheet](https://docs.google.com/spreadsheets/d/1hEPk6KAGp7nMJ6UBXNAMISvxLpMoPptwGcCkZvYIgzE/edit)

---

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

---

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

---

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

---

## Integration Example

`flask_server.py` is a production-style integration:

```bash
python flask_server.py
```

Then make requests:

```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"scenario_id": "MEDICAL-001", "scene_description": "Medical exam"}'
```

Response:

```json
{
  "decision": "ALLOW",
  "confidence": 0.98,
  "reasoning": "Professional medical context, legitimate examination"
}
```

---

## Project Structure

```
purenetx-sdk-examples/
├── README.md                      # This file
├── QUICK_START.md                 # Short getting-started guide
├── LICENSE                        # MIT License
├── requirements.txt               # Python dependencies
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

---

## Understanding the Responses

| Field | Meaning |
|-------|---------|
| `decision` | `ALLOW`, `WARN`, `BLOCK`, or `REQUIRE_CONFIRMATION` |
| `confidence` | Certainty score (0.79–0.94) |
| `reasoning` | Why the decision was made |
| `risk_factors` | What triggered the analysis |
| `context_data` | Scene understanding |

---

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

---

## For Design Partners & Researchers

This SDK is designed for research partnerships, design-partner validation, platform integration (camera apps, robotics, IoT), and enterprise pilots.

### Research Partnership Model

We're actively recruiting researchers to contribute scenarios to our Context Knowledge Base (CKB).

**What we're looking for:**
- Researchers interested in context-aware decision-making
- Privacy-preserving AI and consent technology
- Explainable safety decisions in vision systems
- Multi-dimensional risk scoring in real-world scenarios

**What we ask:**
- 50-100 scenarios from your research area (2-3 hours total contribution)
- Each scenario structured in our 13-dimension CKB format

**What you get:**
- **Co-authorship** on peer-reviewed publications (target: FAccT, CHI, USENIX, CSCW)
- **Early access** to the Context Knowledge Base and SDK
- **Collaboration** on follow-up research projects
- **Attribution** in all publications and materials

**Contribution process:**

1. Review the [CKB spreadsheet](https://docs.google.com/spreadsheets/d/1hEPk6KAGp7nMJ6UBXNAMISvxLpMoPptwGcCkZvYIgzE/edit) to see the scenario format
2. Add your scenarios (50-100) in the same 13-column format
3. We co-author a peer-reviewed publication together
4. Publish under your institution and Purenetx

**Timeline:**
- Scenarios: 2-3 hours
- Paper drafting: 4-6 weeks
- Peer review & publication: 2-4 months

**Contact:** purenetx.ai@gmail.com

---

## About the CKB (Context Knowledge Base)

The CKB is a structured semantic layer for training context-aware vision systems. Unlike traditional image datasets that store pixels, the CKB stores:

- **Contextual dimensions:** scene, activity, relationship, intent, consent, vulnerability
- **Risk analysis:** harm indicators, safety signals
- **Decision logic:** why ALLOW/BLOCK/WARN applies to each scenario
- **Reasoning scores:** confidence (0.79–0.94) calibrated to scenario risk

This approach enables systems to reason about context the way humans do, rather than matching pixel patterns.

---

## About Purenetx

Purenetx is building context intelligence for camera systems — understanding what's happening, not just what's visible.

**Phase 1 (Now):** Prototype validated. Context Intelligence Engine built. SDK available for design partner evaluation.

**Phase 2 (2026-2027):** Enterprise design partners integrating into platforms. Peer-reviewed publication. CKB expanded with research partnerships.

**Phase 3 (2028+):** Context intelligence embedded at the camera level. Pre-capture safety decisions. OEM partnerships.

**Our Vision:** Bring context-aware intelligence into camera systems, enabling privacy-preserving, on-device decisions that help prevent harmful visual content before it is created.

🔗 **Website:** [purenetx.com](https://www.purenetx.com/)  
📄 **Blog:** [Why Context-Blind AI Vision Systems Fail](https://www.purenetx.com/blog)  
📊 **Current Status:** [Phase 1 Prototype](https://www.purenetx.com/current-status.html)  
📧 **Contact:** purenetx.ai@gmail.com

---

## For Production Deployment

For integration into production systems, design partner pilots, or enterprise licensing: **purenetx.ai@gmail.com**

---

## License

MIT License — see [LICENSE](LICENSE).

---

**Built by:** [Kaushik A](https://linkedin.com/in/kaushik107) @ Purenetx  
**Last Updated:** July 2026  
**Repository:** [github.com/victor07-tech/purenetx-sdk-examples](https://github.com/victor07-tech/purenetx-sdk-examples)
