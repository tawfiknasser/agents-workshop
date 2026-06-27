"""
tool_example.py — SOLUTION (Step 06: give an agent a TOOL)
─────────────────────────────────────────────────────────
A self-contained, runnable example that adds ONE custom tool to ONE agent.

Why this example uses a *custom* tool: it's 100% free, needs no API key, and works
offline. It also shows the #1 reason to give an agent a tool — LLMs are unreliable at
exact math, so we hand that job to real Python code.

Run it:   python tool_example.py
"""

from crewai import Agent, Crew, Task
from crewai.tools import tool

from llm_config import get_llm

llm = get_llm()


# ── 1. Define a tool ──────────────────────────────────────────────────────────
# The @tool decorator turns a normal Python function into something an agent can call.
# The docstring is IMPORTANT: the agent reads it to decide when/how to use the tool.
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
    return f"Runway = {months:.1f} months (cash {cash_on_hand:,.0f} / burn {monthly_burn:,.0f}/mo)."


# ── 2. Give the tool to an agent ──────────────────────────────────────────────
cfo = Agent(
    role="Startup CFO",
    goal="Report the startup's financial runway accurately using the calculator tool.",
    backstory="You are a precise CFO who NEVER guesses at math — you use your tools.",
    tools=[runway_calculator],   # ← this is the whole point of Step 06
    llm=llm,
    verbose=True,
)


# ── 3. Give the agent a task that needs the tool ──────────────────────────────
runway_task = Task(
    description=(
        "The startup has $500,000 in the bank and spends $40,000 per month. "
        "Use the Runway Calculator tool to compute the runway, then state in one "
        "sentence how many months of runway remain."
    ),
    expected_output="One sentence stating the runway in months.",
    agent=cfo,
)


if __name__ == "__main__":
    crew = Crew(agents=[cfo], tasks=[runway_task], verbose=True)
    result = crew.kickoff()
    print("\n" + "=" * 60)
    print("✅ The CFO agent used a real tool to answer:\n")
    print(result)
    print("=" * 60)
