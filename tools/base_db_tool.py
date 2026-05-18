"""Base class: LangChain SQL agent + OpenAI Agents SDK function tool."""

from __future__ import annotations

from abc import ABC, abstractmethod

from agents import function_tool
from langchain.agents import create_agent
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_community.utilities import SQLDatabase
from langchain_core.language_models import BaseChatModel

from tools.config import get_langchain_llm, sqlite_uri


class BaseDBTool(ABC):
    """Runs natural-language questions through a LangChain SQL agent."""

    db_filename: str
    table_name: str
    domain_label: str
    schema_notes: str

    def __init__(self, llm: BaseChatModel | None = None) -> None:
        self.llm = llm or get_langchain_llm()
        self.db = SQLDatabase.from_uri(
            sqlite_uri(self.db_filename),
            include_tables=[self.table_name],
            sample_rows_in_table_info=3,
        )
        self._langchain_agent = self._build_langchain_agent()

    def _build_system_prompt(self) -> str:
        return f"""
You are a SQL expert agent for the {self.domain_label} database.
Given a user question, write and run SQLite queries, then answer in clear natural language.

Database context:
{self.schema_notes}

Rules:
- Dialect: {self.db.dialect}
- Main table: {self.table_name}
- List tables and inspect schema before querying when needed.
- Limit results to at most 10 rows unless the user asks for more.
- Select only columns relevant to the question.
- Double-check queries before execution; fix errors and retry.
- Never run INSERT, UPDATE, DELETE, DROP, or other DML/DDL statements.
- Explain findings in plain language for a non-technical reader.
""".strip()

    def _build_langchain_agent(self):
        toolkit = SQLDatabaseToolkit(db=self.db, llm=self.llm)
        return create_agent(
            self.llm,
            toolkit.get_tools(),
            system_prompt=self._build_system_prompt(),
        )

    def ask(self, question: str) -> str:
        """Run a natural-language question through the LangChain SQL agent."""
        result = self._langchain_agent.invoke(
            {"messages": [{"role": "user", "content": question}]}
        )
        return result["messages"][-1].content

    @abstractmethod
    def openai_tool_name(self) -> str:
        """Registered name for the OpenAI Agents SDK tool."""

    @abstractmethod
    def openai_tool_description(self) -> str:
        """Docstring shown to the orchestrator model."""

    def as_openai_tool(self):
        """Expose this database agent as an OpenAI Agents SDK function tool."""
        instance = self
        name = self.openai_tool_name()
        description = self.openai_tool_description()

        @function_tool(name_override=name, description_override=description)
        def db_tool(question: str) -> str:
            return instance.ask(question)

        return db_tool
