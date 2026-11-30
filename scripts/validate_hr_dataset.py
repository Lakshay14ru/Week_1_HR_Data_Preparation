import pandas as pd
import numpy as np
from pathlib import Path

# -------------------------------------------------
# 1. LOAD CLEANED DATASET
# -------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "dataset" / "cleaned_hr_dataset.csv"

VALIDATION_FILE = BASE_DIR / "dataset" / "validation_results.csv"

STATS_FILE = BASE_DIR / "dataset" / "hr_statistical_summary.csv"

df = pd.read_csv(INPUT_FILE, parse_dates=["JoiningDate"])

REFERENCE_DATE = pd.Timestamp("2026-01-01")

print("=" * 60)
print("HR DATASET VALIDATION")
print("=" * 60)

# Store validation results
results = []


def check(condition, test_name, description):
    """Record whether a validation test passes."""
    status = bool(condition)

    results.append(
        {
            "Test": test_name,
            "Description": description,
            "Status": "PASS" if status else "FAIL",
        }
    )

    print(f"{test_name}: {'PASS' if status else 'FAIL'}")


# -------------------------------------------------
# 2. STRUCTURAL VALIDATION
# -------------------------------------------------

check(len(df) == 500, "Record Count", "Dataset must contain 500 employees")

check(len(df.columns) == 12, "Column Count", "Dataset must contain 12 columns")

check(
    df["EmployeeID"].is_unique,
    "Unique Employee IDs",
    "Every employee must have a unique ID",
)

check(not df.isnull().any().any(), "Missing Values", "No missing values should remain")

check(not df.duplicated().any(), "Duplicate Records", "No duplicate rows should remain")


# -------------------------------------------------
# 3. DATA TYPE VALIDATION
# -------------------------------------------------

check(
    pd.api.types.is_integer_dtype(df["Age"]),
    "Age Data Type",
    "Age must be stored as integer",
)

check(
    pd.api.types.is_integer_dtype(df["MonthlyIncome"]),
    "Salary Data Type",
    "Monthly income must be integer",
)

check(
    pd.api.types.is_datetime64_any_dtype(df["JoiningDate"]),
    "Joining Date Data Type",
    "Joining date must use datetime format",
)


# -------------------------------------------------
# 4. NUMERICAL VALIDATION
# -------------------------------------------------

check(df["Age"].between(18, 65).all(), "Valid Age", "Age must be between 18 and 65")

check(
    (df["MonthlyIncome"] > 0).all(), "Valid Salary", "Monthly income must be positive"
)

check(
    df["PerformanceRating"].between(1, 5).all(),
    "Performance Rating",
    "Rating must be between 1 and 5",
)

check(
    df["JobSatisfaction"].between(1, 5).all(),
    "Job Satisfaction",
    "Satisfaction must be between 1 and 5",
)

check(
    df["YearsAtCompany"].between(0, 40).all(),
    "Company Experience",
    "Tenure must be between 0 and 40 years",
)

check(
    (df["JoiningDate"] <= REFERENCE_DATE).all(),
    "Joining Date Range",
    "Joining date cannot be after reference date",
)


# -------------------------------------------------
# 5. CATEGORICAL VALIDATION
# -------------------------------------------------

valid_departments = {"IT", "HR", "Finance", "Sales", "Marketing", "Operations"}

valid_genders = {"Male", "Female", "Other"}

valid_education = {"Bachelor's", "Master's", "PhD", "Diploma"}

valid_attrition = {"Yes", "No"}

check(
    set(df["Department"].unique()).issubset(valid_departments),
    "Department Categories",
    "Only approved departments are allowed",
)

check(
    set(df["Gender"].unique()).issubset(valid_genders),
    "Gender Categories",
    "Gender values must be standardized",
)

check(
    set(df["Education"].unique()).issubset(valid_education),
    "Education Categories",
    "Education values must be standardized",
)

check(
    set(df["Attrition"].unique()).issubset(valid_attrition),
    "Attrition Categories",
    "Attrition must contain Yes or No",
)


# -------------------------------------------------
# 6. JOB ROLE AND DEPARTMENT CONSISTENCY
# -------------------------------------------------

valid_roles = {
    "IT": "Software Engineer",
    "HR": "HR Executive",
    "Finance": "Financial Analyst",
    "Sales": "Sales Executive",
    "Marketing": "Marketing Manager",
    "Operations": "Operations Analyst",
}

# Identify department and job role mismatches
expected_roles = df["Department"].map(valid_roles)

mismatches = df.loc[
    df["JobRole"] != expected_roles, ["EmployeeID", "Department", "JobRole"]
]

print("\nJOB ROLE MISMATCH DETAILS:")

if mismatches.empty:
    print("No mismatches found.")
else:
    print(mismatches.to_string(index=False))

    print("\nDepartment-wise Job Role Distribution:")
    print(df.groupby(["Department", "JobRole"]).size().to_string())

role_consistency = mismatches.empty

check(
    role_consistency, "Job Role Consistency", "Job roles must match their departments"
)


# -------------------------------------------------
# 7. EXPORT VALIDATION RESULTS
# -------------------------------------------------

validation_df = pd.DataFrame(results)

validation_df.to_csv(VALIDATION_FILE, index=False)

print("\nVALIDATION SUMMARY")

passed = (validation_df["Status"] == "PASS").sum()
failed = (validation_df["Status"] == "FAIL").sum()

print("Total checks:", len(validation_df))
print("Passed:", passed)
print("Failed:", failed)

if failed == 0:
    print("\nALL VALIDATION CHECKS PASSED!")
else:
    print("\nSOME VALIDATION CHECKS FAILED.")
    print(validation_df[validation_df["Status"] == "FAIL"])


# -------------------------------------------------
# 8. STATISTICAL ANALYSIS
# -------------------------------------------------

print("\n" + "=" * 60)
print("HR STATISTICAL SUMMARY")
print("=" * 60)

# Overall statistics
print("\nOverall Employee Statistics:")
print(df.describe())

# Department-wise employee count
print("\nEmployees by Department:")
print(df["Department"].value_counts())

# Average salary by department
print("\nAverage Monthly Income by Department:")
print(df.groupby("Department")["MonthlyIncome"].mean().round(2))

# Average age by department
print("\nAverage Age by Department:")
print(df.groupby("Department")["Age"].mean().round(2))

# Attrition distribution
print("\nAttrition Distribution:")
print(df["Attrition"].value_counts())

# Performance rating distribution
print("\nPerformance Rating Distribution:")
print(df["PerformanceRating"].value_counts().sort_index())

# Job satisfaction distribution
print("\nJob Satisfaction Distribution:")
print(df["JobSatisfaction"].value_counts().sort_index())


# -------------------------------------------------
# 9. EXPORT STATISTICAL SUMMARY
# -------------------------------------------------

summary = pd.DataFrame(
    {
        "Metric": [
            "Total Employees",
            "Average Age",
            "Average Monthly Income",
            "Average Years At Company",
            "Average Performance Rating",
            "Average Job Satisfaction",
            "Total Attrition",
            "Attrition Percentage",
        ],
        "Value": [
            len(df),
            round(df["Age"].mean(), 2),
            round(df["MonthlyIncome"].mean(), 2),
            round(df["YearsAtCompany"].mean(), 2),
            round(df["PerformanceRating"].mean(), 2),
            round(df["JobSatisfaction"].mean(), 2),
            int((df["Attrition"] == "Yes").sum()),
            round((df["Attrition"] == "Yes").mean() * 100, 2),
        ],
    }
)

summary.to_csv(STATS_FILE, index=False)

print("\nStatistical summary exported successfully.")

print("\nValidation file:", VALIDATION_FILE)
print("Statistics file:", STATS_FILE)

print("\nSTEP 5 COMPLETED.")
