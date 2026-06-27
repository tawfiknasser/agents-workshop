"""
tasks.py — SOLUTION (HealthPilot)
─────────────────────────────────
Four chained tasks. Notice how `context=[...]` passes each agent's output forward —
that's the multi-agent collaboration that earns the points.
"""

from crewai import Task

from agents import analyst, pitch_writer, researcher, strategist

research_task = Task(
    description=(
        "Identify ONE specific, painful, underserved problem in the {industry} space. "
        "Describe who suffers, how badly (a number or vivid example), and why now."
    ),
    expected_output="A clear description of one specific problem and exactly who it hurts.",
    agent=researcher,
)

strategy_task = Task(
    description=(
        "Using the identified problem, invent a startup that solves it. Provide a "
        "memorable NAME, a one-line description, the 'magic moment', and how it works."
    ),
    expected_output="Startup name, one-line description, magic moment, and how it works.",
    agent=strategist,
    context=[research_task],
)

market_task = Task(
    description=(
        "Estimate the market for the proposed product: who pays, a rough size "
        "(TAM/SAM/SOM or users x price), and name 2 real competitors with our edge."
    ),
    expected_output="Target payer, market size estimate, and 2 competitors with our wedge.",
    agent=analyst,
    context=[strategy_task],
)

pitch_task = Task(
    description=(
        "Write an investor pitch as EXACTLY 5 slides for the {industry} startup. "
        "Start with the startup name and a one-line description, then these slides "
        "in order with these headings: "
        "1) Problem  2) Solution  3) Market  4) Technology  5) Investment Ask. "
        "On the Technology slide, explain that the startup is powered by a crew of "
        "specialized AI agents. End the Investment Ask with a real number and use of funds."
    ),
    expected_output="A markdown pitch deck with the startup name and exactly 5 titled slides.",
    agent=pitch_writer,
    context=[research_task, strategy_task, market_task],
    output_file="pitch.md",
)
