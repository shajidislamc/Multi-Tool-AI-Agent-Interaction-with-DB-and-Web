"""Heart disease database tool."""

from tools.base_db_tool import BaseDBTool


class HeartDiseaseDBTool(BaseDBTool):
    db_filename = "heart_disease.db"
    table_name = "heart_disease_records"
    domain_label = "heart disease patient records"
    schema_notes = """
Table `heart_disease_records` columns:
- id: row identifier
- age: patient age in years
- sex: 0 = female, 1 = male
- chest_pain_type: chest pain category (integer code)
- resting_blood_pressure: resting blood pressure (mm Hg)
- cholesterol: serum cholesterol (mg/dl)
- fasting_blood_sugar: 1 if fasting blood sugar > 120 mg/dl, else 0
- resting_ecg: resting electrocardiographic results (integer code)
- max_heart_rate: maximum heart rate achieved
- exercise_induced_angina: 1 = yes, 0 = no
- st_depression: ST depression induced by exercise
- st_slope: slope of the peak exercise ST segment
- num_major_vessels: number of major vessels colored by fluoroscopy
- thalassemia: thalassemia type code
- target: 0 = no heart disease, 1 = heart disease present
""".strip()

    def openai_tool_name(self) -> str:
        return "heart_disease_db_tool"

    def openai_tool_description(self) -> str:
        return (
            "Query the heart disease SQLite database using natural language. "
            "Use for questions about cardiac patient demographics, vitals, "
            "and heart-disease outcomes (target column)."
        )
