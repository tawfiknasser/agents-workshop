# ⚙️ 01 — Setup (15 minutes)

Goal: by the end of this page you can run **one agent** that says hello.

Everything here is **free and open source**. You'll choose **one** LLM provider.
We list them best-first for this workshop.

---

## 1. Prerequisites

- **Python 3.10 – 3.12** (`python --version`)
- **git**
- ~2 GB free disk if you use a local model

```bash
git clone https://github.com/nassertawfik_microsoft/agentic-workshop-tlv.git
cd agentic-workshop-tlv/starter

python -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

---

## 2. Pick ONE free LLM provider

You only need **one**. The starter code switches provider based on the `LLM_PROVIDER`
value in your `.env` file — so you can change your mind later without touching code.

```bash
cp .env.example .env       # then edit .env
```

### 🥇 Option A — Ollama (local, fully open source, no API key) — recommended

Runs an open model **on your laptop**. No sign-up, no key, no rate limits, works offline.

```bash
# Install: https://ollama.com/download  (or: brew install ollama)
ollama pull llama3.1          # 8B, great default (~4.7 GB)
# Smaller/faster alternatives if your laptop is light on RAM:
#   ollama pull llama3.2:3b
#   ollama pull qwen2.5:3b
ollama serve                  # usually auto-starts; leave it running
```

`.env`:
```ini
LLM_PROVIDER=ollama
OLLAMA_MODEL=llama3.1
OLLAMA_BASE_URL=http://localhost:11434
```

### 🥈 Option B — Groq (free cloud tier, runs open models, very fast)

Free API key, runs **open-source** models (Llama 3.3, etc.) on fast hardware.
Great if your laptop can't run a local model.

1. Get a free key at <https://console.groq.com/keys>
2. `.env`:
```ini
LLM_PROVIDER=groq
GROQ_API_KEY=gsk_your_key_here
GROQ_MODEL=llama-3.3-70b-versatile
```

### 🥉 Option C — Google Gemini (free tier, proprietary)

A free API tier. Proprietary model — included for convenience, but prefer A or B if
you want a fully open-source stack.

1. Get a free key at <https://aistudio.google.com/app/apikey>
2. `.env`:
```ini
LLM_PROVIDER=gemini
GEMINI_API_KEY=your_key_here
GEMINI_MODEL=gemini/gemini-1.5-flash
```

### 🧪 Option D — Hugging Face Inference (free tier, open models)

Open models hosted by Hugging Face. Free tier is rate-limited but fine for a workshop.

1. Get a free token at <https://huggingface.co/settings/tokens>
2. `.env`:
```ini
LLM_PROVIDER=huggingface
HUGGINGFACE_API_KEY=hf_your_token_here
HUGGINGFACE_MODEL=huggingface/meta-llama/Llama-3.1-8B-Instruct
```

> 🆓 **Whichever you pick, no payment is ever required for this workshop.**
> If a cloud free tier rate-limits you, switch `LLM_PROVIDER=ollama` and keep going.

---

## 3. Smoke test — "hello agent"

This confirms your LLM + CrewAI are wired up. It runs a *single* agent.

```bash
python hello_agent.py
```

Expected: the agent prints a short, cheerful greeting and a fun fact about startups.
If you see that, **you're ready.** 🎉

### Troubleshooting

| Symptom | Fix |
|---|---|
| `Connection refused` (Ollama) | Run `ollama serve` in another terminal |
| `model not found` (Ollama) | `ollama pull llama3.1` |
| `AuthenticationError` | Check the API key in `.env` matches your provider |
| `RateLimitError` | Switch to `LLM_PROVIDER=ollama`, or wait a minute |
| `ModuleNotFoundError: crewai` | Activate the venv, re-run `pip install -r requirements.txt` |
| Very slow on local | Use a smaller model: `OLLAMA_MODEL=llama3.2:3b` |

> 💡 If CrewAI ever asks *"Would you like to view your execution traces?"*, just press
> Enter — the starter disables this by default, so you normally won't see it.

➡️ Next: [`02-concepts.md`](02-concepts.md)
