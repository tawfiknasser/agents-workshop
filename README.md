# 🚀 Build a Startup with AI Agents — 2-Hour Workshop

Welcome! In the next **2 hours** you won't build *a chatbot*.

You'll build **a startup** — a virtual company where **every team member is an AI agent**.

Using [CrewAI](https://github.com/crewAIInc/crewAI), your team will assemble a crew of
specialized agents (CEO, Researcher, Engineer, Marketer…) that **collaborate** to invent
a product and prepare an investor pitch.

> 💸 **100% free & open source.** No paid API keys required. You can run everything
> locally with [Ollama](https://ollama.com), or use a free cloud tier
> (Groq / Google Gemini / Hugging Face). See [`docs/01-setup.md`](docs/01-setup.md).

---

## 🎯 The Challenge

**Build a startup in 60 minutes using AI agents.**

Pick an industry:

| 🏥 Healthcare | 🛡️ Cybersecurity | 📚 Education |
|---|---|---|
| 🌍 **Climate** | 🌾 **Agriculture** | 🚗 **Transportation** |

Your final deliverable, produced *by your agents*:

1. **A Startup Idea** — e.g. *HealthPilot: an AI assistant helping chronic-disease
   patients manage medications and symptoms.*
2. **A Multi-Agent System** — your startup team, composed entirely of agents.
3. **A Five-Slide Pitch** — Problem · Solution · Market · Technology · Investment Ask.

---

## ⏱️ Agenda (2 hours, hard stop)

| Time | Block | What happens |
|------|-------|--------------|
| 0:00 – 0:15 | **Setup** | Install tools, pick a free LLM, run "hello agent" |
| 0:15 – 0:35 | **Concepts** | Why multi-agent systems? Agents vs. tools vs. tasks |
| 0:35 – 0:45 | **Form teams** | Choose an industry, sketch your agent org-chart |
| 0:45 – 1:45 | **Build** | Build your startup crew (guided, hands-on) |
| 1:45 – 2:00 | **Pitch** | Each team's agents present a 5-slide pitch |

Full agenda: [`docs/00-agenda.md`](docs/00-agenda.md)

---

## 🗺️ Repository Map

```
agentic-workshop-tlv/
├── README.md              ← you are here
├── docs/                  ← the workshop guide (read these in order)
│   ├── 00-agenda.md
│   ├── 01-setup.md        ← ⚙️ start here to set up your laptop
│   ├── 02-concepts.md     ← 🧠 why multi-agent systems
│   ├── 03-challenge.md    ← 🎯 the challenge brief + rubric
│   ├── 04-build-guide.md  ← 🛠️ step-by-step build instructions
│   ├── 05-pitch-template.md
│   └── 06-add-a-tool.md   ← 🧰 give an agent a tool (challenge step)
├── starter/               ← 👩‍💻 your starting code (with TODOs)
├── solution/              ← ✅ a complete worked example (HealthPilot)
└── slides/                ← 🎤 the 5-slide pitch template
```

---

## ✅ Quickstart (TL;DR)

```bash
# 1. Clone
git clone https://github.com/nassertawfik_microsoft/agentic-workshop-tlv.git
cd agentic-workshop-tlv/starter

# 2. Create a virtual environment & install
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 3. Pick a free LLM (easiest = local Ollama)
ollama pull llama3.1               # see docs/01-setup.md for alternatives
cp .env.example .env               # then edit .env

# 4. Run the starter crew
python main.py
```

Stuck? Every step is explained in [`docs/01-setup.md`](docs/01-setup.md).

---

## 🧑‍🏫 For Instructors

A facilitation guide, timing tips, and a grading rubric live in
[`docs/03-challenge.md`](docs/03-challenge.md). The `solution/` folder is a complete,
runnable reference you can demo if a team gets stuck.

Happy hacking — now go build a company. 🦄
