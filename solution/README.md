# ✅ Solution — HealthPilot (reference implementation)

A complete, runnable **4-agent** crew you can demo or compare against. Industry: Healthcare.

```
Researcher → Strategist → Market Analyst → Pitch Writer  →  pitch.md
```

## Run it

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env             # pick a free LLM (defaults to Ollama + Healthcare)
python main.py                   # writes pitch.md
```

## What to look at

| File | Why it's interesting |
|---|---|
| `agents.py` | 4 agents with distinct, opinionated backstories |
| `tasks.py` | `context=[...]` chaining — the collaboration that scores points |
| `crew.py` | All 4 agents/tasks registered, run sequentially |
| `pitch.example.md` | A **sample output** — your quality bar for the 5 slides |

## How this maps to the rubric

- **It runs** → `python main.py` produces `pitch.md`.
- **Team design** → 4 distinct roles, each justified.
- **Collaboration** → every task after the first uses `context=[...]`.
- **Idea quality** → one specific problem (medication non-adherence).
- **The pitch** → exactly 5 slides in the required order.

Instructors: demo this if a team stalls, or show it at the end to compare approaches.
