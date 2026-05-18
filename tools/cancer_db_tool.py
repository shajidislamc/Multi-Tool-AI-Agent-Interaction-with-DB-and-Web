"""Cancer patient database tool."""

from tools.base_db_tool import BaseDBTool


class CancerDBTool(BaseDBTool):
    db_filename = "cancer.db"
    table_name = "cancer_patient_records"
    domain_label = "cancer risk patient records"
    schema_notes = """
Table `cancer_patient_records` columns:
- id: row identifier
- age: patient age in years
- gender: 0 = female, 1 = male
- bmi: body mass index
- smoking: smoking status code (integer)
- genetic_risk: genetic risk level (integer)
- physical_activity: physical activity score
- alcohol_intake: alcohol intake score
- cancer_history: 1 = prior cancer history, 0 = none
- diagnosis: 1 = positive cancer diagnosis, 0 = negative
""".strip()

    def openai_tool_name(self) -> str:
        return "cancer_db_tool"

    def openai_tool_description(self) -> str:
        return (
            "Query the cancer patient SQLite database using natural language. "
            "Use for questions about lifestyle factors, risk indicators, "
            "and cancer diagnosis outcomes."
        )
