import pandas as pd
import numpy as np
from pathlib import Path

# -------------------------------------------------
# 1. DEFINE FILE PATHS
# -------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "dataset" / "original_hr_dataset.csv"
OUTPUT_FILE = BASE_DIR / "dataset" / "cleaned_hr_dataset.csv"
LOG_FILE = BASE_DIR / "dataset" / "cleaning_summary.csv"

# Fixed reference date for reproducible tenure calculations
REFERENCE_DATE = pd.Timestamp("2026-01-01")

# Load original dataset
df = pd.read_csv(INPUT_FILE)

# Store initial information
initial_rows = len(df)
initial_missing = int(df.isnull().sum().sum())
initial_duplicates = int(df.duplicated().sum())

cleaning_log = []


def log_step(step, description, affected):
    cleaning_log.append(
        {"Step": step, "Description": description, "AffectedRecords": affected}
    )


print("=" * 60)
print("HR DATA CLEANING PROCESS")
print("=" * 60)


# -------------------------------------------------
# 2. REMOVE DUPLICATE RECORDS
# -------------------------------------------------

before = len(df)

df = df.drop_duplicates(subset="EmployeeID", keep="first").copy()

removed = before - len(df)

log_step("Duplicate Removal", "Removed duplicate employee IDs", removed)

print(f"\nDuplicate records removed: {removed}")


# -------------------------------------------------
# 3. STANDARDIZE COLUMN FORMATS
# -------------------------------------------------

# Remove unnecessary spaces from text columns
text_columns = ["Gender", "Department", "JobRole", "Education", "Attrition"]

for column in text_columns:
    df[column] = df[column].str.strip()


# Standardize department names
df["Department"] = (
    df["Department"]
    .str.lower()
    .map(
        {
            "it": "IT",
            "hr": "HR",
            "human resources": "HR",
            "finance": "Finance",
            "sales": "Sales",
            "marketing": "Marketing",
            "operations": "Operations",
        }
    )
)


# Standardize gender
df["Gender"] = df["Gender"].str.title()


# Standardize education
df["Education"] = (
    df["Education"]
    .str.lower()
    .map(
        {
            "bachelor's": "Bachelor's",
            "bachelors": "Bachelor's",
            "master's": "Master's",
            "phd": "PhD",
            "diploma": "Diploma",
        }
    )
)


# Standardize attrition
df["Attrition"] = df["Attrition"].str.title()


# -------------------------------------------------
# 4. CORRECT JOB ROLE CONSISTENCY
# -------------------------------------------------

# In this simulated dataset, each department has
# one predefined job role.

department_role_mapping = {
    "IT": "Software Engineer",
    "HR": "HR Executive",
    "Finance": "Financial Analyst",
    "Sales": "Sales Executive",
    "Marketing": "Marketing Manager",
    "Operations": "Operations Analyst",
}

# Update job roles according to standardized departments
df["JobRole"] = df["Department"].map(department_role_mapping)


log_step(
    "Category Standardization",
    "Standardized department, gender, education, attrition and job roles",
    30,
)


# -------------------------------------------------
# 5. CONVERT NUMERICAL COLUMNS
# -------------------------------------------------

# Convert salary values into numeric format
df["MonthlyIncome"] = (
    df["MonthlyIncome"]
    .astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)

df["MonthlyIncome"] = pd.to_numeric(df["MonthlyIncome"], errors="coerce")


# Convert other numerical columns
numeric_columns = ["Age", "PerformanceRating", "JobSatisfaction", "YearsAtCompany"]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")


# -------------------------------------------------
# 6. HANDLE INVALID NUMERICAL VALUES
# -------------------------------------------------

# Age should be between 18 and 65
invalid_age = df["Age"].notna() & ~df["Age"].between(18, 65)

invalid_age_count = int(invalid_age.sum())

df.loc[invalid_age, "Age"] = np.nan


# Salary cannot be negative or zero
invalid_income = df["MonthlyIncome"].notna() & (df["MonthlyIncome"] <= 0)

invalid_income_count = int(invalid_income.sum())

df.loc[invalid_income, "MonthlyIncome"] = np.nan


# Performance rating should be between 1 and 5
invalid_performance = df["PerformanceRating"].notna() & ~df[
    "PerformanceRating"
].between(1, 5)

invalid_performance_count = int(invalid_performance.sum())

df.loc[invalid_performance, "PerformanceRating"] = np.nan


# Job satisfaction should be between 1 and 5
invalid_satisfaction = df["JobSatisfaction"].notna() & ~df["JobSatisfaction"].between(
    1, 5
)

invalid_satisfaction_count = int(invalid_satisfaction.sum())

df.loc[invalid_satisfaction, "JobSatisfaction"] = np.nan


# Record invalid numerical values in cleaning log
log_step("Invalid Age", "Replaced invalid ages with missing values", invalid_age_count)

log_step(
    "Invalid Salary",
    "Replaced invalid salaries with missing values",
    invalid_income_count,
)

log_step(
    "Invalid Performance",
    "Replaced invalid performance ratings",
    invalid_performance_count,
)

log_step(
    "Invalid Satisfaction",
    "Replaced invalid satisfaction scores",
    invalid_satisfaction_count,
)


# -------------------------------------------------
# 7. HANDLE JOINING DATES
# -------------------------------------------------

# Parse mixed date formats
df["JoiningDate"] = pd.to_datetime(
    df["JoiningDate"], format="mixed", dayfirst=True, errors="coerce"
)


# Identify missing or invalid dates
invalid_dates = df["JoiningDate"].isna()

invalid_date_count = int(invalid_dates.sum())


# Estimate invalid joining dates using recorded tenure
# Convert tenure into whole days to avoid datetime precision errors
estimated_days = (df.loc[invalid_dates, "YearsAtCompany"] * 365.25).round().astype(int)


estimated_dates = REFERENCE_DATE - pd.to_timedelta(estimated_days, unit="D")


# Assign estimated dates
df.loc[invalid_dates, "JoiningDate"] = estimated_dates


log_step(
    "Date Correction",
    "Parsed dates and estimated invalid dates using recorded tenure",
    invalid_date_count,
)


# Recalculate employee tenure using standardized joining dates
df["YearsAtCompany"] = ((REFERENCE_DATE - df["JoiningDate"]).dt.days / 365.25).round(1)


# -------------------------------------------------
# 8. HANDLE MISSING VALUES
# -------------------------------------------------

# Numerical columns: replace missing values with median
numerical_fill_columns = [
    "Age",
    "MonthlyIncome",
    "JobSatisfaction",
    "PerformanceRating",
]

for column in numerical_fill_columns:

    missing_count = int(df[column].isna().sum())

    median_value = df[column].median()

    df[column] = df[column].fillna(median_value)

    log_step(
        "Missing Value Imputation",
        f"Filled missing {column} using median",
        missing_count,
    )


# Categorical columns: replace missing values with mode
categorical_fill_columns = ["Gender", "Education", "Department"]

for column in categorical_fill_columns:

    missing_count = int(df[column].isna().sum())

    mode_value = df[column].mode()[0]

    df[column] = df[column].fillna(mode_value)

    log_step(
        "Missing Value Imputation", f"Filled missing {column} using mode", missing_count
    )


# -------------------------------------------------
# 9. CORRECT FINAL DATA TYPES
# -------------------------------------------------

df["Age"] = df["Age"].round().astype(int)

df["MonthlyIncome"] = df["MonthlyIncome"].round().astype(int)

df["PerformanceRating"] = df["PerformanceRating"].round().astype(int)

df["JobSatisfaction"] = df["JobSatisfaction"].round().astype(int)


# -------------------------------------------------
# 10. FINAL VALIDATION
# -------------------------------------------------

print("\nFINAL DATASET VALIDATION")

print("\nDataset shape:", df.shape)

print("\nRemaining missing values:")
print(df.isnull().sum())

print("\nRemaining duplicate records:")
print(df.duplicated().sum())

print("\nEmployee ID uniqueness:")
print(df["EmployeeID"].is_unique)

print("\nAge range:")
print(df["Age"].min(), "-", df["Age"].max())

print("\nMonthly income range:")
print(df["MonthlyIncome"].min(), "-", df["MonthlyIncome"].max())

print("\nPerformance rating range:")
print(df["PerformanceRating"].min(), "-", df["PerformanceRating"].max())

print("\nJob satisfaction range:")
print(df["JobSatisfaction"].min(), "-", df["JobSatisfaction"].max())

print("\nDepartment categories:")
print(df["Department"].unique())

print("\nJob role distribution:")
print(df.groupby(["Department", "JobRole"]).size())


# -------------------------------------------------
# 11. EXPORT CLEANED DATASET AND CLEANING LOG
# -------------------------------------------------

df.to_csv(OUTPUT_FILE, index=False)

cleaning_summary = pd.DataFrame(cleaning_log)

cleaning_summary.to_csv(LOG_FILE, index=False)


print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED SUCCESSFULLY")
print("=" * 60)

print("Original records:", initial_rows)
print("Final records:", len(df))
print("Duplicate records initially:", initial_duplicates)
print("Missing values initially:", initial_missing)
print("Missing values finally:", int(df.isnull().sum().sum()))

print("\nCleaned dataset saved at:")
print(OUTPUT_FILE)

print("\nCleaning summary saved at:")
print(LOG_FILE)
