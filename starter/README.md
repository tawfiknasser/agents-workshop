# 👩‍💻 Starter — your startup crew

This is a **complete, working 3-agent crew**. You'll customize it during the build hour.

## Run it

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env             # then edit: pick a free LLM + your industry
python hello_agent.py            # smoke test — confirms your LLM works
python main.py                   # runs the crew → writes pitch.md
```

Need help choosing a free LLM? → [`../docs/01-setup.md`](../docs/01-setup.md)

## Files

| File | What it is | Do you edit it? |
|---|---|---|
| `.env` | Your LLM + industry settings | ✅ yes (copy from `.env.example`) |
| `agents.py` | Your AI employees (role/goal/backstory) | ✅ **most edits here** |
| `tasks.py` | The work tickets, chained via `context=[...]` | ✅ yes |
| `crew.py` | Assembles agents + tasks into a crew | ✅ when adding agents |
| `main.py` | Entry point — runs the crew | ▫️ rarely |
| `llm_config.py` | Picks your free LLM from `.env` | ▫️ no (unless curious) |
| `hello_agent.py` | One-agent setup smoke test | ▫️ no |

## What to build

Follow [`../docs/04-build-guide.md`](../docs/04-build-guide.md) step by step. Goal: a
crew of **≥3 agents** that collaborate to produce a **5-slide `pitch.md`**.

Stuck? A full worked example is in [`../solution/`](../solution/).
