# 🧠 02 — Why Multi-Agent Systems? (20 minutes)

## The big idea

> A single LLM call is a **smart intern**.
> A multi-agent system is a **team** of smart interns who each own a job and hand work
> to each other.

You *could* prompt one model: *"invent a startup and write a pitch."* It works… kind of.
But it mixes research, strategy, and writing into one blurry response. Real companies
don't work that way — and neither should your AI.

## Single agent vs. multi-agent

| | 🤖 Single agent | 👥 Multi-agent crew |
|---|---|---|
| Focus | Does everything, mediocre at all | Each agent has **one job**, does it well |
| Prompt | One giant prompt | Small, role-specific prompts |
| Debugging | "Why is the whole thing wrong?" | "The *Researcher* gave bad data" — fix one |
| Collaboration | None | Agents pass outputs to each other |
| Mirrors reality | ❌ | ✅ a real org-chart |

## The 4 building blocks in CrewAI

Think of it like staffing a company:

| CrewAI concept | Startup analogy | What it is |
|---|---|---|
| **Agent** | An employee | A role + goal + backstory + an LLM |
| **Task** | A work ticket | A specific job assigned to an agent |
| **Tool** | A skill / app | A function an agent can call (web search, etc.) |
| **Crew** | The company | The agents + tasks + how they run together |

```
        ┌─────────────────────── Crew (the company) ───────────────────────┐
        │                                                                   │
        │   Agent: Researcher  ──task──▶  Agent: Strategist ──task──▶       │
        │   (finds the problem)           (designs the product)            │
        │                                          │                        │
        │                                          ▼                        │
        │                              Agent: Pitch Writer                  │
        │                              (writes the 5 slides)                │
        └───────────────────────────────────────────────────────────────────┘
                                       │
                                       ▼
                                   pitch.md
```

## Two ways a crew can run

- **Sequential** (default, use this today): Task 1 → Task 2 → Task 3. The output of one
  feeds the next. Predictable and easy to reason about.
- **Hierarchical** (advanced): a *manager* agent delegates to workers. Powerful, but skip
  it today — sequential is enough to win.

## A great agent has 3 things

```python
Agent(
    role="Senior Market Researcher",        # WHO they are
    goal="Find a real, painful problem in the {industry} space",  # WHAT success means
    backstory="You spent 10 years at a VC firm spotting unmet needs...",  # WHY they're good
)
```

The **backstory** isn't decoration — it steers the model's behavior. A "skeptical
investor" agent will critique; a "visionary founder" agent will dream. Same model,
different employees.

## Why this matters beyond the workshop

Multi-agent patterns power real systems: research assistants, coding agents, customer
support, data pipelines. Learning to **decompose a goal into roles** is the core skill.
You're not learning a library — you're learning to **manage a team of AIs**.

➡️ Next: pick your industry and draw your org-chart → [`03-challenge.md`](03-challenge.md)
