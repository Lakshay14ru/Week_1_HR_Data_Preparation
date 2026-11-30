import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
from pathlib import Path

# Reproducibility: same dataset every time we run this script
random.seed(42)
np.random.seed(42)

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"
DATASET_DIR.mkdir(exist_ok=True)

# HR dataset categories
departments = ["IT", "HR", "Finance", "Sales", "Marketing", "Operations"]

job_roles = [
    "Software Engineer",
    "HR Executive",
    "Financial Analyst",
    "Sales Executive",
    "Marketing Manager",
    "Operations Analyst",
]

genders = ["Male", "Female", "Other"]
education_levels = ["Bachelor's", "Master's", "PhD", "Diploma"]

# Generate 500 simulated employee records
records = []

start_date = datetime(2018, 1, 1)
end_date = datetime(2025, 12, 31)

for i in range(1, 501):

    age = random.randint(21, 60)
    department = random.choice(departments)

    # Assign a job role based on the department
    department_roles = {
        "IT": ["Software Engineer"],
        "HR": ["HR Executive"],
        "Finance": ["Financial Analyst"],
        "Sales": ["Sales Executive"],
        "Marketing": ["Marketing Manager"],
        "Operations": ["Operations Analyst"],
    }

    job_role = random.choice(department_roles[department])

    joining_date = start_date + timedelta(
        days=random.randint(0, (end_date - start_date).days)
    )

    years_at_company = round(
        max(0, (datetime(2026, 1, 1) - joining_date).days / 365.25), 1
    )

    record = {
        "EmployeeID": f"EMP{i:04d}",
        "Age": age,
        "Gender": random.choice(genders),
        "Department": department,
        "JobRole": job_role,
        "Education": random.choice(education_levels),
        "MonthlyIncome": random.randint(18000, 150000),
        "JoiningDate": joining_date.strftime("%Y-%m-%d"),
        "YearsAtCompany": years_at_company,
        "PerformanceRating": random.randint(1, 5),
        "JobSatisfaction": random.randint(1, 5),
        "Attrition": random.choice(["Yes", "No"]),
    }

    records.append(record)

# Convert records into a DataFrame
df = pd.DataFrame(records)

# -------------------------------------------------
# INTRODUCE DATA QUALITY ISSUES FOR CLEANING PRACTICE
# -------------------------------------------------

# 1. Introduce missing values
for column in ["Age", "Gender", "MonthlyIncome", "Education", "JobSatisfaction"]:
    indices = np.random.choice(df.index, size=10, replace=False)
    df.loc[indices, column] = np.nan

# 2. Introduce duplicate employee records
duplicate_rows = df.sample(n=10, random_state=42)
df = pd.concat([df, duplicate_rows], ignore_index=True)

# 3. Introduce inconsistent department formats
df.loc[0:4, "Department"] = "it"
df.loc[5:9, "Department"] = " IT "
df.loc[10:14, "Department"] = "human resources"

# 4. Introduce inconsistent categorical values
df.loc[15:19, "Gender"] = "female"
df.loc[20:24, "Education"] = "bachelors"
df.loc[25:29, "Attrition"] = "YES"

# 5. Introduce incorrect numerical values
df.loc[30, "Age"] = 150
df.loc[31, "Age"] = -5
df.loc[32, "MonthlyIncome"] = -10000
df.loc[33, "PerformanceRating"] = 7
df.loc[34, "JobSatisfaction"] = 0
df.loc[35, "YearsAtCompany"] = 80

# 6. Introduce inconsistent income formats
# Convert column to object to allow mixed data types
df["MonthlyIncome"] = df["MonthlyIncome"].astype("object")

df.loc[36:39, "MonthlyIncome"] = "₹45000"

# 7. Introduce inconsistent date formats
df.loc[40, "JoiningDate"] = "15/06/2022"
df.loc[41, "JoiningDate"] = "12-08-2021"
df.loc[42, "JoiningDate"] = "not_available"

# Export original dataset
output_file = DATASET_DIR / "original_hr_dataset.csv"

df.to_csv(output_file, index=False)

# Display dataset information
print("=" * 50)
print("HR DATASET GENERATION COMPLETED")
print("=" * 50)

print(f"Total records: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print(f"Dataset saved at: {output_file}")

print("\nFirst 5 employee records:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated().sum())
