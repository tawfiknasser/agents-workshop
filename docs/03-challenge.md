# 🎯 03 — The Challenge (brief + rubric)

## Your mission

> **Build a startup in 60 minutes using AI agents.**

You are the founders. But you don't do the work — **your agents do.** Your job is to
*design the team* and *direct it*.

## Step 1 — Pick an industry (2 min)

Choose **one**:

| 🏥 Healthcare | 🛡️ Cybersecurity | 📚 Education |
|---|---|---|
| 🌍 **Climate** | 🌾 **Agriculture** | 🚗 **Transportation** |

Set it once in your `.env` (or `main.py`): `INDUSTRY=Healthcare`.

## Step 2 — Draw your org-chart (5 min)

On paper or a whiteboard, decide your agents. A solid starting team:

```
   🔬 Researcher  →  🧠 Strategist  →  ✍️ Pitch Writer
   (find the pain)   (design product)  (write 5 slides)
```

Then add **one** agent that makes your startup yours, e.g.:

- 📊 **Market Analyst** — sizes the market, finds competitors
- 🛡️ **Risk Officer** — pokes holes (great for cybersecurity/healthcare)
- 💰 **CFO** — defines the investment ask and use of funds
- 🎨 **Brand Designer** — names the company, writes the tagline

> ✅ **Requirement: at least 3 agents** with clearly distinct roles.

## Step 3 — Build it (the rest of the hour)

Go to [`04-build-guide.md`](04-build-guide.md) and follow the steps. You start from the
working `starter/` crew — never a blank file.

## Step 4 — Final deliverables

Your **agents** must produce all three:

1. **Startup Idea** — a name + one-sentence description.
   _Example: **HealthPilot** — an AI assistant helping chronic-disease patients manage
   medications and symptoms._
2. **Multi-Agent System** — your running crew (the code).
3. **Five-Slide Pitch** — written to `pitch.md`:
   1. **Problem** — who hurts, and how badly
   2. **Solution** — your product, in plain language
   3. **Market** — who pays, how big
   4. **Technology** — how it works (bonus: how *agents* power it)
   5. **Investment Ask** — how much, and what you'll do with it

---

## 🏆 Grading rubric (100 pts)

| Criteria | Pts | What we look for |
|---|---|---|
| **It runs** | 25 | Crew executes end-to-end, produces `pitch.md` |
| **Team design** | 25 | ≥3 agents, each with a distinct, justified role |
| **Collaboration** | 15 | Agents pass work to each other (tasks chained) |
| **Idea quality** | 15 | A real, specific problem — not "AI for everything" |
| **The pitch** | 15 | All 5 slides present, clear, and persuasive |
| **Flair** | 5 | A tool, a 4th+ agent, a great name, a clever twist |

> 🎤 **Demo:** 90-second pitch per team. Read your best slides out loud. Bonus points if
> you let an agent "present" by printing the pitch live.

---

## 🧑‍🏫 Instructor facilitation notes

- **Keep teams to 3–4 people.** Pair the loudest with the quietest.
- **Float during the build hour.** The #1 blocker is `.env` / LLM setup — fix fast.
- **Push for end-to-end early.** If a team is perfecting one agent at 1:15, intervene.
- **The `solution/` folder** (HealthPilot) is a complete reference. Demo it if a team is
  stuck, or show it at the end to compare.
- **Cut scope, not quality.** A 3-agent crew that runs beats a 6-agent crew that hangs.

➡️ Next: [`04-build-guide.md`](04-build-guide.md)
