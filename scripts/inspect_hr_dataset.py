import pandas as pd
from pathlib import Path

# Define project directories
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "dataset" / "original_hr_dataset.csv"

# Load original HR dataset
df = pd.read_csv(INPUT_FILE)

print("=" * 60)
print("HR DATASET - EXPLORATORY DATA INSPECTION")
print("=" * 60)

# 1. Dataset dimensions
print("\n1. DATASET DIMENSIONS")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Display first five records
print("\n2. FIRST FIVE RECORDS")
print(df.head())

# 3. Dataset information and data types
print("\n3. DATASET INFORMATION")
df.info()

# 4. Missing values
print("\n4. MISSING VALUES")
missing = df.isnull().sum()
print(missing[missing > 0])

print("\nMissing value percentage:")
print((df.isnull().mean() * 100).round(2))

# 5. Duplicate records
print("\n5. DUPLICATE RECORDS")
print("Total duplicate rows:", df.duplicated().sum())

print("\nDuplicate Employee IDs:", df["EmployeeID"].duplicated().sum())

# 6. Numerical statistical summary
print("\n6. NUMERICAL SUMMARY")
print(df.describe(include="all"))

# 7. Unique categorical values
print("\n7. CATEGORICAL VALUE INSPECTION")

categorical_columns = ["Gender", "Department", "JobRole", "Education", "Attrition"]

for column in categorical_columns:
    print(f"\n{column}:")
    print(df[column].value_counts(dropna=False))

# 8. Check potentially incorrect numerical values
print("\n8. NUMERICAL VALIDATION")

print("Age below 18 or above 65:")
print(df[(df["Age"] < 18) | (df["Age"] > 65)][["EmployeeID", "Age"]])

print("\nNegative income:")
income = pd.to_numeric(
    df["MonthlyIncome"].astype(str).str.replace("₹", "", regex=False), errors="coerce"
)
print(df[income < 0][["EmployeeID", "MonthlyIncome"]])

print("\nInvalid performance ratings:")
print(df[~df["PerformanceRating"].between(1, 5)])

print("\nInvalid job satisfaction scores:")
print(df[~df["JobSatisfaction"].between(1, 5)])

print("\nUnrealistic company experience:")
print(df[df["YearsAtCompany"] > 40][["EmployeeID", "YearsAtCompany"]])

# 9. Date format inspection
print("\n9. JOINING DATE INSPECTION")
print(df["JoiningDate"].tail(15))

print("\nInspection completed successfully.")
