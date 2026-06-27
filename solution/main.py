"""
main.py — SOLUTION (HealthPilot)
────────────────────────────────
Run the reference crew:   python main.py
Defaults to Healthcare; change INDUSTRY in .env to re-theme it.
"""

from crew import build_crew
from llm_config import get_industry


def main() -> None:
    industry = get_industry()

    print("=" * 60)
    print(f"🚀 Founding an AI-agent startup in: {industry}")
    print("=" * 60 + "\n")

    crew = build_crew()
    result = crew.kickoff(inputs={"industry": industry})

    print("\n" + "=" * 60)
    print("✅ Done! Your 5-slide pitch was written to: pitch.md")
    print("=" * 60 + "\n")
    print(result)


if __name__ == "__main__":
    main()
