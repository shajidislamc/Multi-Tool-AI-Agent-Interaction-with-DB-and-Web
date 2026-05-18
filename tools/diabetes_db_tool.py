"""Diabetes patient database tool."""

from tools.base_db_tool import BaseDBTool


class DiabetesDBTool(BaseDBTool):
    db_filename = "diabetes.db"
    table_name = "diabetes_patient_records"
    domain_label = "diabetes patient records"
    schema_notes = """
Table `diabetes_patient_records` columns:
- id: row identifier
- pregnancies: number of pregnancies
- glucose: plasma glucose concentration
- blood_pressure: diastolic blood pressure (mm Hg)
- skin_thickness: triceps skin fold thickness (mm)
- insulin: 2-hour serum insulin (mu U/ml)
- bmi: body mass index
- diabetes_pedigree_function: diabetes pedigree function score
- age: age in years
- outcome: 1 = diabetes positive, 0 = negative
""".strip()

    def openai_tool_name(self) -> str:
        return "diabetes_db_tool"

    def openai_tool_description(self) -> str:
        return (
            "Query the diabetes patient SQLite database using natural language. "
            "Use for questions about glucose, BMI, insulin, age, "
            "and diabetes outcomes."
        )
