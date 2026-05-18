"""DB-specific agents exposed as OpenAI Agents SDK tools."""

from tools.base_db_tool import BaseDBTool
from tools.cancer_db_tool import CancerDBTool
from tools.config import configure_openai_agents_sdk, get_langchain_llm
from tools.diabetes_db_tool import DiabetesDBTool
from tools.heart_disease_db_tool import HeartDiseaseDBTool
from tools.medical_web_search_tool import MedicalWebSearchTool


def get_db_tools(llm=None, include_web_search: bool = True):
    """Return OpenAI Agents SDK function tools for all three databases."""
    heart = HeartDiseaseDBTool(llm=llm)
    cancer = CancerDBTool(llm=llm)
    diabetes = DiabetesDBTool(llm=llm)
    tools = [
        heart.as_openai_tool(),
        cancer.as_openai_tool(),
        diabetes.as_openai_tool(),
    ]
    if include_web_search:
        tools.append(MedicalWebSearchTool().as_openai_tool())
    return tools


__all__ = [
    "BaseDBTool",
    "CancerDBTool",
    "configure_openai_agents_sdk",
    "DiabetesDBTool",
    "get_db_tools",
    "get_langchain_llm",
    "HeartDiseaseDBTool",
    "MedicalWebSearchTool",
]
