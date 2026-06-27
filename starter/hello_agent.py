"""
hello_agent.py
──────────────
Setup smoke test. Runs ONE agent to confirm your free LLM + CrewAI work.
Run it after editing .env:   python hello_agent.py
"""

from crewai import Agent, Crew, Task

from llm_config import get_llm


def main() -> None:
    llm = get_llm()

    greeter = Agent(
        role="Friendly Startup Mentor",
        goal="Welcome a new founder and share one motivating fact about startups.",
        backstory="You are an upbeat mentor who loves helping first-time founders.",
        llm=llm,
        verbose=True,
    )

    say_hello = Task(
        description="Greet the new founder in 2 sentences and share one fun startup fact.",
        expected_output="A short, cheerful greeting plus one fun fact about startups.",
        agent=greeter,
    )

    crew = Crew(agents=[greeter], tasks=[say_hello], verbose=True)
    result = crew.kickoff()

    print("\n" + "=" * 60)
    print("✅ Your LLM + CrewAI are working! Agent said:\n")
    print(result)
    print("=" * 60)


if __name__ == "__main__":
    main()
