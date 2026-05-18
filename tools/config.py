"""Shared configuration for LLM and database paths."""

import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DB_DIR = BASE_DIR / "DBs"

GITHUB_MODELS_BASE_URL = os.getenv(
    "GITHUB_MODELS_BASE_URL", "https://models.github.ai/inference"
)
GITHUB_MODELS_MODEL = os.getenv("GITHUB_MODELS_MODEL", "openai/gpt-4.1")


def _github_token() -> str:
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise ValueError(
            "GITHUB_TOKEN is required. Set it in the environment or in .env."
        )
    return token


def get_langchain_llm() -> ChatOpenAI:
    """LangChain chat model backed by GitHub Models (OpenAI-compatible API)."""
    return ChatOpenAI(
        model=GITHUB_MODELS_MODEL,
        api_key=_github_token(),
        base_url=GITHUB_MODELS_BASE_URL,
        temperature=0,
    )


def configure_openai_agents_sdk() -> None:
    """Point the OpenAI Agents SDK at GitHub Models."""
    from openai import AsyncOpenAI

    from agents import set_default_openai_client, set_tracing_disabled

    set_tracing_disabled(True)
    set_default_openai_client(
        AsyncOpenAI(
            api_key=_github_token(),
            base_url=GITHUB_MODELS_BASE_URL,
        )
    )


def sqlite_uri(db_filename: str) -> str:
    path = (DB_DIR / db_filename).resolve()
    return f"sqlite:///{path}"
