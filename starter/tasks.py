"""
tasks.py
────────
The work tickets. Each Task is a job assigned to one agent.

The magic of multi-agent COLLABORATION is `context=[...]`: it feeds the output of
earlier tasks into a later one, so agents build on each other's work.

👉 You'll edit the pitch task (Step 4) and add a task for your 4th agent (Step 3).
"""

from crewai import Task

from agents import pitch_writer, researcher, strategist

# 1) Research the problem.
research_task = Task(
    description=(
        "Identify ONE specific, painful, underserved problem in the {industry} space. "
        "Describe who suffers, how badly, and why it matters now. Be concrete."
    ),
    expected_output="A clear description of one specific problem and who it hurts.",
    agent=researcher,
)

# 2) Turn the problem into a startup + product (builds on the research).
strategy_task = Task(
    description=(
        "Using the identified problem, invent a startup that solves it. Provide: "
        "a memorable startup NAME, a one-line description, and how the product works."
    ),
    expected_output="A startup name, one-line description, and how the product works.",
    agent=strategist,
    context=[research_task],  # ← receives the researcher's output
)

# 3) Write the 5-slide pitch (builds on everything above) and save it to pitch.md.
pitch_task = Task(
    description=(
        "Write an investor pitch as EXACTLY 5 slides for the {industry} startup. "
        "Start with the startup name and a one-line description, then these slides "
        "in order with these headings: "
        "1) Problem  2) Solution  3) Market  4) Technology  5) Investment Ask. "
        "On the Technology slide, mention that the startup is powered by a crew of "
        "specialized AI agents."
    ),
    expected_output="A markdown pitch deck with the startup name and exactly 5 titled slides.",
    agent=pitch_writer,
    context=[research_task, strategy_task],
    output_file="pitch.md",  # ← CrewAI writes the final pitch here
)


# 👉 ADD A TASK FOR YOUR 4TH AGENT HERE (Step 3). Example for a Market Analyst:
#
# from agents import analyst
# market_task = Task(
#     description=(
#         "Estimate the market for the proposed product: who pays, rough size, "
#         "and 2 real competitors. Be concrete."
#     ),
#     expected_output="Target customer, market size estimate, and 2 competitors.",
#     agent=analyst,
#     context=[strategy_task],
# )
# Then add market_task to context=[...] of pitch_task, and register both in crew.py.
