"""Medical web search tool for general medical knowledge."""

from __future__ import annotations

import os
from typing import Any

from agents import function_tool
from dotenv import load_dotenv
from tavily import TavilyClient


class MedicalWebSearchTool:
    """Search the web for general medical knowledge using Tavily."""

    def __init__(self) -> None:
        load_dotenv()
        api_key = os.environ.get("TAVILY_API_KEY")
        if not api_key:
            raise ValueError(
                "TAVILY_API_KEY is required. Set it in the environment or in .env."
            )
        self._client = TavilyClient(api_key=api_key)

    def openai_tool_name(self) -> str:
        return "medical_web_search_tool"

    def openai_tool_description(self) -> str:
        return (
            "Search the web for general medical knowledge only. "
            "Do not use for diagnosis, treatment, or patient-specific advice."
        )

    def _is_general_query(self, query: str) -> bool:
        lowered = query.lower()
        risky_markers = [
            "my ",
            "i have",
            "i am",
            "diagnose",
            "treat",
            "treatment",
            "symptom",
            "symptoms",
            "what should i do",
            "is it serious",
        ]
        return not any(marker in lowered for marker in risky_markers)

    def search(self, query: str) -> str:
        if not self._is_general_query(query):
            return (
                "This tool is limited to general medical knowledge and cannot help "
                "with diagnosis or personal medical advice."
            )

        response: dict[str, Any] = self._client.search(
            query=query,
            search_depth="basic",
            max_results=5,
        )
        results = response.get("results", [])
        if not results:
            return "No relevant sources found."

        lines = []
        for item in results:
            title = item.get("title", "Untitled")
            url = item.get("url", "")
            snippet = item.get("content", "")
            lines.append(f"- {title}\n  {url}\n  {snippet}")

        return "\n".join(lines)

    def as_openai_tool(self):
        instance = self
        name = self.openai_tool_name()
        description = self.openai_tool_description()

        @function_tool(name_override=name, description_override=description)
        def web_search_tool(query: str) -> str:
            return instance.search(query)

        return web_search_tool
