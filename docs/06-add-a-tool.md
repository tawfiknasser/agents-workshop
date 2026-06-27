# 🧰 06 — Give an Agent a Tool (challenge step)

So far your agents can only *think and write*. **Tools** let an agent **do** things:
run a calculation, search the web, read a file, call an API. This step asks you to give
**one tool to one agent** — it's the single biggest upgrade to what your crew can do.

> 🎯 **Your task:** add **one tool** to **one agent**, and have a task that uses it.

## Why tools matter

An LLM *predicts text* — it's great at language but unreliable at exact facts and math.
A tool hands that job to **real code** (or a real data source), so the answer is correct
and verifiable. In a real startup, this is how an agent checks live prices, queries a
database, or sizes a market with actual numbers instead of guessing.

```
Agent (thinks)  ──calls──▶  Tool (does)  ──returns──▶  Agent (uses the result)
```

---

## ✅ Example (free, no API key): a custom "Runway Calculator"

This is the recommended example — it runs offline, costs nothing, and demonstrates the
core idea: an agent calling real Python instead of guessing at math.

A complete runnable version lives in
[`../solution/tool_example.py`](../solution/tool_example.py) — try it:

```bash
cd solution
python tool_example.py
```

### Step-by-step

**1. Define the tool** with the `@tool` decorator. The **docstring matters** — the agent
reads it to decide when and how to call the tool.

```python
from crewai.tools import tool

@tool("Runway Calculator")
def runway_calculator(cash_on_hand: float, monthly_burn: float) -> str:
    """Calculate a startup's financial runway in months.

    Args:
        cash_on_hand: total cash the startup has, in dollars.
        monthly_burn: how much the startup spends per month, in dollars.
    """
    if monthly_burn <= 0:
        return "Error: monthly_burn must be greater than 0."
    months = cash_on_hand / monthly_burn
    return f"Runway = {months:.1f} months."
```

**2. Give the tool to an agent** via `tools=[...]`:

```python
cfo = Agent(
    role="Startup CFO",
    goal="Report the startup's runway accurately using the calculator tool.",
    backstory="You are a precise CFO who NEVER guesses at math — you use your tools.",
    tools=[runway_calculator],          # ← the whole point of this step
    llm=llm,
    verbose=True,
)
```

**3. Write a task that needs the tool:**

```python
runway_task = Task(
    description=(
        "The startup has $500,000 in the bank and spends $40,000 per month. "
        "Use the Runway Calculator tool to compute the runway, then state in one "
        "sentence how many months remain."
    ),
    expected_output="One sentence stating the runway in months.",
    agent=cfo,
)
```

**4. Run it** and watch the agent *call the tool* (you'll see the tool invocation in the
verbose log) — the math is now exact, not hallucinated.

> 🧠 **Model tip:** tool-calling works best with `llama3.1:8b` (the default), Groq, or
> Gemini. Very small models like `llama3.2:3b` *can* call tools but sometimes loop by
> repeating the same call — if that happens, switch `OLLAMA_MODEL=llama3.1` in `.env`.

> 💡 **Where to plug this into your startup:** give the tool to your **Market Analyst** or
> add a **CFO** agent, then feed its result into the `pitch_task` via `context=[...]` so
> the number shows up on your **Market** or **Investment Ask** slide.

---

## 🌐 Optional upgrade: a real web-search tool (free tier, needs a key)

Want an agent that researches *live* data? Use a prebuilt tool from `crewai-tools`
(already installed). `SerperDevTool` uses a **free** Serper.dev key:

```python
# get a free key at https://serper.dev  →  put SERPER_API_KEY in your .env
from crewai_tools import SerperDevTool

search = SerperDevTool()
researcher = Agent(..., tools=[search])   # now the researcher can search the web
```

No key? **Skip it** — the custom `runway_calculator` above already satisfies this step and
needs nothing but Python.

---

## ✅ Done when…

- [ ] One agent has a `tools=[...]` entry.
- [ ] A task instructs the agent to use it.
- [ ] You can see the tool being called in the verbose output.

➡️ Back to the [build guide](04-build-guide.md) · or wire the result into your
[pitch](05-pitch-template.md).
