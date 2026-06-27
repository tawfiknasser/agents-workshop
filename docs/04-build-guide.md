# 🛠️ 04 — Build Guide (the build hour)

You'll go from the working starter crew → **your** startup crew, step by step. Each step
ends with something you can **run**. Don't skip the runs — they catch mistakes early.

The starter (`starter/`) is already a complete, working 3-agent crew. Files:

```
starter/
├── llm_config.py     ← picks your free LLM from .env (don't edit unless curious)
├── agents.py         ← your agents live here   ← you edit this
├── tasks.py          ← your tasks live here     ← you edit this
├── crew.py           ← assembles the crew
├── main.py           ← run this
└── hello_agent.py    ← the setup smoke test
```

---

## Step 0 — Run the starter unchanged (10 min)

```bash
cd starter
python main.py
```

You should see three agents (Researcher → Strategist → Pitch Writer) think out loud and
finally write a `pitch.md`. **If this works, the hard part is done.** Everything below is
customization.

---

## Step 1 — Set your industry (1 min)

In `.env`:
```ini
INDUSTRY=Healthcare
```
Re-run `python main.py`. Notice the agents now talk about your industry. The `{industry}`
placeholder flows from `.env` → tasks → agents. That's the power of parameterizing.

---

## Step 2 — Re-theme your agents (15 min)

Open `agents.py`. Each agent is a `role` + `goal` + `backstory`. Make them *yours*.

```python
researcher = Agent(
    role="Senior Healthcare Researcher",
    goal="Find one specific, painful, underserved problem in {industry}.",
    backstory=(
        "You spent a decade in hospital operations and saw where patients "
        "fall through the cracks. You hate vague problems and love specifics."
    ),
    llm=llm,
    verbose=True,
)
```

💡 **Tips for good agents**
- Make the backstory *opinionated*. "Skeptical ex-VC" behaves differently from "eager intern".
- One job per agent. If a backstory lists 5 duties, split it into 2 agents.
- Keep goals measurable: "find **one** problem", "write **exactly 5** slides".

Run again. Read the output. Tune the backstories. This loop *is* the workshop.

---

## Step 3 — Add a 4th agent (15 min)

Pick one that fits your industry (see [`03-challenge.md`](03-challenge.md) for ideas).
Example — a **Market Analyst**:

```python
# in agents.py
analyst = Agent(
    role="Market Analyst",
    goal="Estimate market size and name 2 real competitors for the proposed product.",
    backstory="You turn fuzzy ideas into TAM/SAM/SOM numbers and a competitive landscape.",
    llm=llm,
    verbose=True,
)
```

```python
# in tasks.py — give them a task that uses the strategist's output
market_task = Task(
    description=(
        "Given the proposed product, estimate the market: who pays, rough size, "
        "and 2 real competitors. Be concrete; cite reasoning."
    ),
    expected_output="A short market analysis: target customer, market size, 2 competitors.",
    agent=analyst,
    context=[strategy_task],   # ← receives the strategist's output
)
```

```python
# in crew.py — register the new agent + task (mind the order!)
agents = [researcher, strategist, analyst, pitch_writer]
tasks  = [research_task, strategy_task, market_task, pitch_task]
```

> 🔗 **`context=[...]`** is how agents collaborate — it feeds one task's output into the
> next. This is the single most important line for "multi-agent collaboration" points.

Run again. Confirm the analyst's findings show up in the final pitch.

---

## Step 4 — Make the pitch a real file (10 min)

The final `pitch_task` should write **exactly 5 slides** to `pitch.md`. In `tasks.py`:

```python
pitch_task = Task(
    description=(
        "Write an investor pitch as EXACTLY 5 slides for the {industry} startup. "
        "Use this order and headings: "
        "1) Problem  2) Solution  3) Market  4) Technology  5) Investment Ask. "
        "Include the startup name and a one-line description at the top."
    ),
    expected_output="A markdown pitch deck with exactly 5 titled slides.",
    agent=pitch_writer,
    context=[research_task, strategy_task, market_task],
    output_file="pitch.md",     # ← CrewAI writes the result here
)
```

Run. Open `pitch.md`. **This is your deliverable.**

---

## Step 5 — Polish & freeze (5 min)

- Read `pitch.md` out loud. Is the Problem specific? Is the Ask concrete?
- Fix the single worst thing. Then **stop** — you're shipping.

---

## 🧰 Bonus (only if you have time)

Give an agent a real **tool** so it can *do* things, not just think — run a calculation,
search the web, call an API. There's a dedicated, free, no-key walkthrough for this:

➡️ **[`06-add-a-tool.md`](06-add-a-tool.md)** — add one tool to one agent (with a runnable
example).

No key needed — the example uses a custom Python tool. Tools are flair, not a requirement.

➡️ Final step: [`05-pitch-template.md`](05-pitch-template.md)
