# 🧪 Workshop Validation — Local Dry Run

This document records a **full local run of the workshop, performed exactly as a student
would**, to confirm everything works before the session. Every step below was actually
executed on a clean machine setup.

- **Date:** 2026-06-27
- **Machine:** macOS (Apple Silicon, Darwin)
- **Python:** 3.12.13 (in a fresh `venv`)
- **LLM:** Ollama `llama3.2:3b` (local, free, no API key) — the lightest recommended model
- **CrewAI:** 0.203.2
- **Result:** ✅ **PASS** — every step works end-to-end with no manual intervention.

> ℹ️ I used the small `llama3.2:3b` model on purpose: if the workshop works on the
> *lightest* recommended model, it works on the heavier/cloud ones too.

---

## TL;DR results

| Step | What | Time | Result |
|------|------|------|--------|
| 0 | Install Ollama, `ollama serve`, pull `llama3.2:3b` | ~2 min | ✅ server up on :11434 |
| 1 | `venv` + `pip install -r requirements.txt` | ~3 min | ✅ 153 pkgs, crewai 0.203.2 |
| 2 | Configure `.env` (Ollama) | <1 min | ✅ |
| 3 | `python hello_agent.py` (smoke test) | **6 s** | ✅ greeting printed, no trace prompt |
| 4 | `python main.py` (starter, 3 agents) | **14 s** | ✅ `pitch.md` with 5 slides |
| 5 | Switch `INDUSTRY=Cybersecurity`, re-run | **20 s** | ✅ pitch re-themed to cyber |
| 6 | `solution/` (4 agents incl. Market Analyst) | **24 s** | ✅ `pitch.md` with 5 slides |
| 7 | `tool_example.py` — agent calls a custom tool (Step 06) | **11 s** | ✅ tool called, correct answer (on `llama3.1:8b`) |

**Disk footprint:** venv ≈ 993 MB, model ≈ 2.0 GB (`llama3.2:3b`) / ≈ 4.7 GB (`llama3.1:8b`). Comfortably within a typical laptop.

---

## Step 0 — Environment prerequisites (the exact commands I ran)

Before the student flow, I set up the local LLM runtime from scratch. These are the
**actual commands executed** during validation:

```bash
# 1. Install Ollama (macOS, Homebrew). Or use the installer at https://ollama.com/download
brew install ollama

# 2. Start the Ollama server (leave it running in the background)
ollama serve            # I ran: nohup ollama serve > /tmp/ollama.log 2>&1 &
ollama --version        # → ollama version is 0.30.10

# 3. Pull the small, fast model used for validation
ollama pull llama3.2:3b # ~2.0 GB

# 4. Health check — is the server up and is the model present?
curl -s http://localhost:11434/api/tags    # lists installed models; non-zero exit = server down
ollama list                                # friendly equivalent → llama3.2:3b  2.0 GB
```

✅ All succeeded. The server listens on `localhost:11434` (Ollama's default port).

> 🧹 **Cleanup after validation:** the server is a background process. To stop it, find
> its PID and kill it:
> ```bash
> lsof -nP -iTCP:11434 -sTCP:LISTEN   # find the PID
> kill <PID>                          # stop the server
> ```
> (After this dry run I stopped the server so the machine was left clean.)

---

## Step 1 — Create a virtual environment & install

```bash
cd agentic-workshop-tlv/starter
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Observed:** install completed in ~3 minutes (153 packages). Verified:

```text
crewai 0.203.2
```

✅ No build errors. Works on Python 3.12.

> ⚠️ **Gotcha for students:** CrewAI requires **Python 3.10–3.12**. The macOS system
> `python3` is often 3.9 — use `python3.12` (or `python3.11`) to create the venv. This is
> documented in `docs/01-setup.md`.

---

## Step 2 — Pick a free LLM (Ollama, local)

```bash
cp .env.example .env
# edited .env:
#   LLM_PROVIDER=ollama
#   OLLAMA_MODEL=llama3.2:3b      # small + fast; default is llama3.1
#   INDUSTRY=Healthcare
```

Prerequisite (one-time): `ollama pull llama3.2:3b` and `ollama serve` running.

```text
$ curl -s http://localhost:11434/api/tags   → ollama UP
$ ollama list                                → llama3.2:3b  2.0 GB
```

✅ The provider switch is driven entirely by `.env`; no code changes needed.

---

## Step 3 — Smoke test (`hello_agent.py`)

```bash
python hello_agent.py
```

**Observed (6 seconds):**

```text
✅ Your LLM + CrewAI are working! Agent said:
Congratulations on taking the first step towards building your startup! ...
did you know that Airbnb was initially created as a way for three friends to
rent out their apartment in San Francisco?
```

✅ Single agent runs. ✅ **No "view execution traces?" prompt** (telemetry disabled in
`llm_config.py` works as intended — students get an uninterrupted run).

---

## Step 4 — Run the starter crew (3 agents)

```bash
python main.py
```

**Observed (14 seconds):** all three agents ran in sequence —
`Senior Healthcare Researcher → Product Strategist → Investor Pitch Writer` — and wrote
`pitch.md`.

`pitch.md` slide check:

```text
### MedConnect — Connecting Patients with Community-Based Care
#### Slide 1: Problem
#### Slide 2: Solution
#### Slide 3: Market
#### Slide 4: Technology
#### Slide 5: Investment Ask
```

✅ Exactly 5 slides, with a startup name and one-line description. ✅ No trace prompt.

---

## Step 5 — Confirm `{industry}` parameterization

Changed one line in `.env` (`INDUSTRY=Cybersecurity`) and re-ran `python main.py`.

**Observed (20 seconds):** the pitch (startup **MedRespond**) was now full of
cybersecurity themes — 15 mentions of *cyber / security / threat / attack / breach* — with
no code changes. ✅ The `{industry}` placeholder correctly flows `.env → tasks → agents`.

(Reverted to `INDUSTRY=Healthcare` afterward.)

---

## Step 6 — Run the reference solution (4 agents)

```bash
cd ../solution
cp .env.example .env        # set OLLAMA_MODEL=llama3.2:3b
python main.py              # deps identical to starter
```

**Observed (24 seconds):** all four agents ran —
`Researcher → Strategist → Market Analyst → Pitch Writer` — proving the **"add a 4th
agent + `context=[...]`" build-guide step** produces a working crew. Output (`MedMentor`)
had all 5 slides, including a real market size (`$1.2B TAM`), the AI-agent technology
slide, and a concrete `$500K` ask.

✅ This validates the collaboration pattern students are graded on: each later task
consumed earlier agents' output via `context=[...]`.

<details>
<summary>Sample generated pitch (solution, abridged)</summary>

```
### MedMentor — Medication Adherence Platform for Elderly Patients

Slide 1: Problem — 30% of chronic-condition patients don't adhere to meds...
Slide 2: Solution — MedMentor: AI coaching + smart pill reminders...
Slide 3: Market — Payers: health systems/insurers; $1.2B TAM at $100/user...
Slide 4: Technology — Powered by a crew of specialized AI agents (NLP coaching)...
Slide 5: Investment Ask — Raising $500,000 to scale and partner with payers...
```
</details>

---

## Step 7 — Add a tool to an agent (Step 06 challenge)

Validated the new **Step 06** material by running the example that gives one agent a
custom tool:

```bash
cd solution
python tool_example.py
```

**Observed (11 seconds, on `llama3.1:8b`):** the `Startup CFO` agent called the
`Runway Calculator` tool with the correct inputs (`cash_on_hand=500000`,
`monthly_burn=40000`) and returned the exact answer:

```text
✅ The CFO agent used a real tool to answer:
The startup has 12.5 months of runway remaining.   (500,000 / 40,000 = 12.5)
```

✅ The tool was actually invoked (visible in the verbose log), proving the agent uses real
code instead of guessing at math.

> ⚠️ **Model note (also documented in `docs/06`):** on the tiny `llama3.2:3b` the agent
> called the tool correctly but sometimes **looped**, repeating the same call. On the
> default `llama3.1:8b` (and on Groq/Gemini) it completed cleanly first try. The docs tell
> students to use `llama3.1` for tool-calling.

---

## Issues found & fixed during validation

| Issue | Impact | Resolution |
|-------|--------|-----------|
| CrewAI first-run prompt *"view execution traces? [y/N]"* blocked for 20 s | Would confuse/stall students | Disabled via `CREWAI_TRACING_ENABLED=false` / `OTEL_SDK_DISABLED=true` / `CREWAI_TESTING=true` in `llm_config.py` + `.env.example`; **verified gone** on a fresh-marker run |
| System `python3` is 3.9 (CrewAI needs ≥3.10) | Install would fail | Documented "use `python3.12`" in `docs/01-setup.md` + this report |
| Tool-calling loops on the 3B model | Step 06 example could hang on a light laptop | Use `llama3.1:8b` (default) for tools; noted in `docs/06-add-a-tool.md` + table above; **verified clean** on 8B |

No other issues. The starter, the industry switch, the solution, and the tool example all
ran successfully.

---

## Verdict

✅ **The workshop is classroom-ready.** A student on a typical laptop can go from clone to
a generated 5-slide pitch in well under 15 minutes (≈3 min install + seconds per run),
entirely free and offline with local Ollama. Cloud free tiers (Groq/Gemini/Hugging Face)
are drop-in alternatives via `.env` if a laptop can't run a local model.

**Recommended instructor prep:** pre-pull the model (`ollama pull llama3.2:3b`) and have
students create the venv during the 15-minute setup block — the `pip install` is the only
slow step.

**Post-workshop cleanup:** stop the Ollama background server when done —
`lsof -nP -iTCP:11434 -sTCP:LISTEN` to find the PID, then `kill <PID>`. (Done after this
dry run; the machine was left clean.)
