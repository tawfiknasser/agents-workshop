"""
crew.py — SOLUTION (HealthPilot)
────────────────────────────────
Four agents, four tasks, run sequentially.
"""

from crewai import Crew, Process

from agents import analyst, pitch_writer, researcher, strategist
from tasks import market_task, pitch_task, research_task, strategy_task


def build_crew() -> Crew:
    return Crew(
        agents=[researcher, strategist, analyst, pitch_writer],
        tasks=[research_task, strategy_task, market_task, pitch_task],
        process=Process.sequential,
        verbose=True,
    )
