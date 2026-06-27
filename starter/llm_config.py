"""
llm_config.py
─────────────
One job: read your .env and return a configured CrewAI LLM for the FREE provider
you chose. You normally don't need to edit this — change providers in .env instead.

Supported (all free): ollama (local) | groq | gemini | huggingface
"""

import os

from crewai import LLM
from dotenv import load_dotenv

load_dotenv()

# Keep CrewAI's anonymous telemetry off and avoid the first-run "view traces?" prompt,
# so the workshop runs cleanly and offline. (Students can flip these in .env.)
os.environ.setdefault("CREWAI_TRACING_ENABLED", "false")
os.environ.setdefault("OTEL_SDK_DISABLED", "true")
os.environ.setdefault("CREWAI_TESTING", "true")


def get_llm() -> LLM:
    """Return a CrewAI LLM based on LLM_PROVIDER in your .env file."""
    provider = os.getenv("LLM_PROVIDER", "ollama").strip().lower()

    if provider == "ollama":
        # Fully local & open source. No API key. Requires `ollama serve` running.
        return LLM(
            model=f"ollama/{os.getenv('OLLAMA_MODEL', 'llama3.1')}",
            base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        )

    if provider == "groq":
        _require("GROQ_API_KEY", provider)
        return LLM(
            model=f"groq/{os.getenv('GROQ_MODEL', 'llama-3.3-70b-versatile')}",
            api_key=os.getenv("GROQ_API_KEY"),
        )

    if provider == "gemini":
        _require("GEMINI_API_KEY", provider)
        return LLM(
            model=os.getenv("GEMINI_MODEL", "gemini/gemini-1.5-flash"),
            api_key=os.getenv("GEMINI_API_KEY"),
        )

    if provider == "huggingface":
        _require("HUGGINGFACE_API_KEY", provider)
        return LLM(
            model=os.getenv(
                "HUGGINGFACE_MODEL",
                "huggingface/meta-llama/Llama-3.1-8B-Instruct",
            ),
            api_key=os.getenv("HUGGINGFACE_API_KEY"),
        )

    raise ValueError(
        f"Unknown LLM_PROVIDER='{provider}'. "
        "Use one of: ollama, groq, gemini, huggingface (see .env.example)."
    )


def get_industry() -> str:
    """The startup industry, from .env (defaults to Healthcare)."""
    return os.getenv("INDUSTRY", "Healthcare").strip()


def _require(var: str, provider: str) -> None:
    if not os.getenv(var):
        raise EnvironmentError(
            f"LLM_PROVIDER={provider} needs {var} set in your .env file.\n"
            f"See docs/01-setup.md for how to get a free {provider} key, "
            f"or switch to LLM_PROVIDER=ollama for a local, key-free option."
        )
