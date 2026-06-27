"""
agents.py
─────────
Your startup team. Each Agent is an "employee": a role + goal + backstory + an LLM.

👉 THIS IS THE FILE YOU EDIT MOST.
   - Re-theme these agents for YOUR industry.
   - Add a 4th agent (see docs/04-build-guide.md, Step 3).

Tip: the {industry} placeholder is filled in automatically from your .env value.
"""

from crewai import Agent

from llm_config import get_llm

llm = get_llm()


# 1) The Researcher — finds a real, painful problem worth solving.
researcher = Agent(
    role="Senior {industry} Researcher",
    goal="Find ONE specific, painful, underserved problem in the {industry} space.",
    backstory=(
        "You have a decade of field experience in {industry}. You despise vague "
        "problems and insist on a concrete, real-world pain point with a clear victim."
    ),
    llm=llm,
    verbose=True,
)

# 2) The Strategist — turns the problem into a product + startup idea.
strategist = Agent(
    role="{industry} Product Strategist",
    goal="Invent a compelling product and startup that solves the researcher's problem.",
    backstory=(
        "You are a serial founder who turns painful problems into simple, lovable "
        "products. You always give the startup a memorable name and a one-line pitch."
    ),
    llm=llm,
    verbose=True,
)

# 3) The Pitch Writer — packages everything into a 5-slide investor pitch.
pitch_writer = Agent(
    role="Investor Pitch Writer",
    goal="Write a crisp, persuasive 5-slide investor pitch.",
    backstory=(
        "You have written pitch decks that raised millions. You are concise, concrete, "
        "and you always follow the exact slide structure investors expect."
    ),
    llm=llm,
    verbose=True,
)


# 👉 ADD YOUR 4TH AGENT HERE (uncomment & customize):
#
# analyst = Agent(
#     role="Market Analyst",
#     goal="Estimate market size and name 2 real competitors for the product.",
#     backstory="You turn fuzzy ideas into TAM/SAM/SOM numbers and a competitive map.",
#     llm=llm,
#     verbose=True,
# )
