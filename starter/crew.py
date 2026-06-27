"""
crew.py
───────
Assembles your agents + tasks into a Crew (your "company") and runs them in order.

When you add a 4th agent + task, register them in the lists below (mind the order —
tasks run top to bottom in `sequential` mode).
"""

from crewai import Crew, Process

from agents import pitch_writer, researcher, strategist
from tasks import pitch_task, research_task, strategy_task


def build_crew() -> Crew:
    return Crew(
        agents=[researcher, strategist, pitch_writer],
        tasks=[research_task, strategy_task, pitch_task],
        process=Process.sequential,  # task 1 → task 2 → task 3
        verbose=True,
    )

    # 👉 When you add your 4th agent (e.g. analyst) and its task (e.g. market_task):
    #    agents=[researcher, strategist, analyst, pitch_writer]
    #    tasks=[research_task, strategy_task, market_task, pitch_task]
