"""
Convert CSV datasets (heart, cancer, diabetes) into SQLite databases
with meaningful table names and correct column types.
"""

import csv
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def create_heart_disease_db():
    """Create heart_disease.db from heart.csv"""
    db_path = os.path.join(BASE_DIR, "heart_disease.db")
    csv_path = os.path.join(BASE_DIR, "heart.csv")

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.execute("DROP TABLE IF EXISTS heart_disease_records")
    cur.execute("""
        CREATE TABLE heart_disease_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            age INTEGER NOT NULL,
            sex INTEGER NOT NULL,
            chest_pain_type INTEGER NOT NULL,
            resting_blood_pressure INTEGER NOT NULL,
            cholesterol INTEGER NOT NULL,
            fasting_blood_sugar INTEGER NOT NULL,
            resting_ecg INTEGER NOT NULL,
            max_heart_rate INTEGER NOT NULL,
            exercise_induced_angina INTEGER NOT NULL,
            st_depression REAL NOT NULL,
            st_slope INTEGER NOT NULL,
            num_major_vessels INTEGER,
            thalassemia INTEGER,
            target INTEGER NOT NULL
        )
    """)

    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Strip \r from values if present
            row = {k.strip(): v.strip() for k, v in row.items()}
            cur.execute("""
                INSERT INTO heart_disease_records (
                    age, sex, chest_pain_type, resting_blood_pressure, cholesterol,
                    fasting_blood_sugar, resting_ecg, max_heart_rate,
                    exercise_induced_angina, st_depression, st_slope,
                    num_major_vessels, thalassemia, target
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                int(row["age"]),
                int(row["sex"]),
                int(row["cp"]),
                int(row["trestbps"]),
                int(row["chol"]),
                int(row["fbs"]),
                int(row["restecg"]),
                int(row["thalach"]),
                int(row["exang"]),
                float(row["oldpeak"]),
                int(row["slope"]),
                int(row["ca"]) if row.get("ca") else None,
                int(row["thal"]) if row.get("thal") else None,
                int(row["target"]),
            ))

    conn.commit()

    count = cur.execute("SELECT COUNT(*) FROM heart_disease_records").fetchone()[0]
    print(f"✅ heart_disease.db created — {count} rows in 'heart_disease_records'")

    conn.close()


def create_cancer_db():
    """Create cancer.db from cancer.csv"""
    db_path = os.path.join(BASE_DIR, "cancer.db")
    csv_path = os.path.join(BASE_DIR, "cancer.csv")

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.execute("DROP TABLE IF EXISTS cancer_patient_records")
    cur.execute("""
        CREATE TABLE cancer_patient_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            age INTEGER NOT NULL,
            gender INTEGER NOT NULL,
            bmi REAL NOT NULL,
            smoking INTEGER NOT NULL,
            genetic_risk INTEGER NOT NULL,
            physical_activity REAL NOT NULL,
            alcohol_intake REAL NOT NULL,
            cancer_history INTEGER NOT NULL,
            diagnosis INTEGER NOT NULL
        )
    """)

    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row = {k.strip(): v.strip() for k, v in row.items()}
            cur.execute("""
                INSERT INTO cancer_patient_records (
                    age, gender, bmi, smoking, genetic_risk,
                    physical_activity, alcohol_intake, cancer_history, diagnosis
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                int(row["Age"]),
                int(row["Gender"]),
                float(row["BMI"]),
                int(row["Smoking"]),
                int(row["GeneticRisk"]),
                float(row["PhysicalActivity"]),
                float(row["AlcoholIntake"]),
                int(row["CancerHistory"]),
                int(row["Diagnosis"]),
            ))

    conn.commit()

    count = cur.execute("SELECT COUNT(*) FROM cancer_patient_records").fetchone()[0]
    print(f"✅ cancer.db created — {count} rows in 'cancer_patient_records'")

    conn.close()


def create_diabetes_db():
    """Create diabetes.db from diabetes.csv"""
    db_path = os.path.join(BASE_DIR, "diabetes.db")
    csv_path = os.path.join(BASE_DIR, "diabetes.csv")

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.execute("DROP TABLE IF EXISTS diabetes_patient_records")
    cur.execute("""
        CREATE TABLE diabetes_patient_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pregnancies INTEGER NOT NULL,
            glucose INTEGER NOT NULL,
            blood_pressure INTEGER NOT NULL,
            skin_thickness INTEGER NOT NULL,
            insulin INTEGER NOT NULL,
            bmi REAL NOT NULL,
            diabetes_pedigree_function REAL NOT NULL,
            age INTEGER NOT NULL,
            outcome INTEGER NOT NULL
        )
    """)

    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row = {k.strip(): v.strip() for k, v in row.items()}
            cur.execute("""
                INSERT INTO diabetes_patient_records (
                    pregnancies, glucose, blood_pressure, skin_thickness,
                    insulin, bmi, diabetes_pedigree_function, age, outcome
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                int(row["Pregnancies"]),
                int(row["Glucose"]),
                int(row["BloodPressure"]),
                int(row["SkinThickness"]),
                int(row["Insulin"]),
                float(row["BMI"]),
                float(row["DiabetesPedigreeFunction"]),
                int(row["Age"]),
                int(row["Outcome"]),
            ))

    conn.commit()

    count = cur.execute("SELECT COUNT(*) FROM diabetes_patient_records").fetchone()[0]
    print(f"✅ diabetes.db created — {count} rows in 'diabetes_patient_records'")

    conn.close()


if __name__ == "__main__":
    create_heart_disease_db()
    create_cancer_db()
    create_diabetes_db()
    print("\n🎉 All databases created successfully!")
