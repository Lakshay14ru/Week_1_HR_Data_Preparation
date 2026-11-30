 <div align="center">

# 📊 HR Data Preparation & Analysis

### Data Collection · Cleaning · Validation · Statistical Analysis

Transforming raw HR employee data into clean, reliable, and analysis-ready data using Python.

<br>

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Computing-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Validation](https://img.shields.io/badge/Validation-19%2F19%20Passed-success)

<br>

**[📂 Repository](https://github.com/Lakshay14ru/Week_1_HR_Data_Preparation)**

</div>

---

## 📖 Overview

**HR Data Preparation & Analysis** is a Python-based data preparation project that demonstrates the process of collecting, inspecting, cleaning, validating, and analyzing HR employee data.

The project uses a simulated HR dataset containing intentional data quality issues to demonstrate practical data preprocessing techniques.

The objective is to transform inconsistent raw employee records into a structured, reliable, and analysis-ready dataset.

The workflow includes missing-value handling, duplicate removal, data correction, automated validation, statistical analysis, and data visualization.

---

## ✨ Key Highlights

| | |
|---|---|
| 📂 **Data Collection** | Created a simulated HR dataset containing 510 initial records |
| 🔍 **Data Inspection** | Examined dataset dimensions, columns, data types and quality |
| 🧹 **Data Cleaning** | Handled missing values, duplicate records and inconsistent data |
| ✅ **Data Validation** | Implemented automated validation with 19 successful checks |
| 📊 **Statistical Analysis** | Generated employee and departmental statistical summaries |
| 📈 **Data Visualization** | Created charts for department distribution, attrition and salary analysis |
| 📄 **Documentation** | Prepared a detailed project report in Microsoft Word |

---

## 🧭 Table of Contents

- [Features](#-features)
- [Project Workflow](#-project-workflow)
- [Data Quality Results](#-data-quality-results)
- [Statistical Insights](#-statistical-insights)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [How to Run](#-how-to-run-the-project)
- [Project Report](#-project-report)
- [Future Scope](#-future-scope)
- [Dataset Disclaimer](#-dataset-disclaimer)
- [Developer](#-developer)

---

## 🚀 Features

<details open>
<summary><strong>📂 HR Dataset Generation & Inspection</strong></summary>

- Generated a simulated HR employee dataset.
- Inspected rows, columns and data types.
- Identified missing values and duplicate records.
- Examined numerical and categorical attributes.
- Evaluated initial data quality.

</details>

<details>
<summary><strong>🧹 Data Cleaning & Preprocessing</strong></summary>

- Handled missing values.
- Identified and removed duplicate records.
- Corrected inconsistent and invalid data.
- Applied appropriate data preprocessing techniques.
- Generated a cleaned HR dataset.

</details>

<details>
<summary><strong>✅ Automated Data Validation</strong></summary>

- Checked missing values after cleaning.
- Verified duplicate removal.
- Checked data consistency.
- Validated the cleaned dataset.
- Generated a validation results CSV file.

</details>

<details>
<summary><strong>📊 Statistical Analysis</strong></summary>

- Average employee age.
- Average monthly income.
- Average years at the company.
- Performance rating analysis.
- Job satisfaction analysis.
- Department-wise employee distribution.
- Attrition analysis.
- Department-wise average salary.

</details>

<details>
<summary><strong>📈 Data Visualization</strong></summary>

Created visualizations to understand:

- Employee distribution across departments.
- Employee attrition distribution.
- Monthly salary comparison across departments.

</details>

---

## ⚙️ Project Workflow

The project follows a structured data preparation workflow:

```text
       HR Dataset Generation
                │
                ▼
        Dataset Inspection
                │
                ▼
        Data Quality Analysis
                │
                ▼
        Data Cleaning
                │
                ▼
       Cleaned HR Dataset
                │
                ▼
       Automated Validation
                │
                ▼
       Statistical Analysis
                │
                ▼
       Data Visualization
                │
                ▼
        Final Project Report
```

---

## 📋 Data Quality Results

The initial dataset contained 510 records with intentional data quality issues.

After preprocessing and validation, the final dataset contained 500 clean and unique records.

### Before vs After Cleaning

| Metric | Before Cleaning | After Cleaning |
|---|---:|---:|
| Total Records | 510 | 500 |
| Missing Cells | 61 | 0 |
| Duplicate Records | 10 | 0 |
| Validation Checks | — | 19 Passed |

<details open>
<summary><strong>🏆 Final Validation Summary</strong></summary>

| Validation Metric | Result |
|---|---:|
| Total Checks Passed | 19 |
| Total Checks Failed | 0 |
| Overall Status | ✅ Successful |

**All 19 validation checks passed successfully.**

</details>

---

## 📊 Statistical Insights

The cleaned HR dataset was used to generate statistical summaries.

| Metric | Result |
|---|---:|
| Average Employee Age | 40.83 years |
| Average Monthly Income | ₹83,908.99 |
| Average Years at Company | 4.01 |
| Average Performance Rating | 3.16 |
| Average Job Satisfaction | 3.06 |

### Department-wise Employee Distribution

| Department | Employees |
|---|---:|
| IT | 97 |
| HR | 94 |
| Operations | 82 |
| Sales | 82 |
| Finance | 77 |
| Marketing | 68 |

### Attrition Analysis

| Attrition Status | Employees | Percentage |
|---|---:|---:|
| Yes | 248 | 49.6% |
| No | 252 | 50.4% |

---

## 🛠 Tech Stack

| Category | Technologies |
|---|---|
| **Programming Language** | Python 3.13 |
| **Data Manipulation** | Pandas |
| **Numerical Computing** | NumPy |
| **Data Visualization** | Matplotlib, Seaborn |
| **Development Environment** | VS Code, Jupyter Notebook |
| **Version Control** | Git |
| **Repository Hosting** | GitHub |

---

## 📂 Project Structure

```text
Week_1_HR_Data_Preparation/
│
├── 📁 dataset/
│   ├── original_hr_dataset.csv
│   ├── cleaned_hr_dataset.csv
│   ├── cleaning_summary.csv
│   ├── validation_results.csv
│   └── hr_statistical_summary.csv
│
├── 📁 notebook/
│   └── HR_Data_Cleaning_and_Validation.ipynb
│
├── 📁 report/
│   └── Week_1_HR_Data_Preparation_Report.docx
│
├── 📁 scripts/
│   ├── generate_hr_dataset.py
│   ├── inspect_hr_dataset.py
│   ├── clean_hr_dataset.py
│   └── validate_hr_dataset.py
│
└── README.md
```

---

## 🏁 Getting Started

### Prerequisites

- Python 3.13
- VS Code or another Python editor
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Lakshay14ru/Week_1_HR_Data_Preparation.git
```

### 2. Navigate to the Project Directory

```bash
cd Week_1_HR_Data_Preparation
```

### 3. Install Required Libraries

```bash
py -3.13 -m pip install pandas numpy matplotlib seaborn jupyter
```

---

## ▶️ How to Run the Project

Execute the Python scripts from the project root directory in the following order.

**Step 1 – Generate HR Dataset**

```bash
py -3.13 scripts/generate_hr_dataset.py
```

**Step 2 – Inspect HR Dataset**

```bash
py -3.13 scripts/inspect_hr_dataset.py
```

**Step 3 – Clean HR Dataset**

```bash
py -3.13 scripts/clean_hr_dataset.py
```

**Step 4 – Validate Cleaned Dataset**

```bash
py -3.13 scripts/validate_hr_dataset.py
```

**Step 5 – Explore Data Analysis**

Open the following notebook in VS Code:

```text
notebook/HR_Data_Cleaning_and_Validation.ipynb
```

Run the notebook cells to explore statistical summaries and visualizations.

---

## 📄 Project Report

A detailed project report is included in the `report/` directory.

The report covers:

- Project introduction and objectives.
- Dataset collection and inspection.
- Data quality issues.
- Data cleaning methodology.
- Validation procedures and results.
- Statistical analysis and visualizations.
- Conclusion and limitations.

---

## 🔮 Future Scope

Potential improvements for this project include:

- Interactive HR analytics dashboard.
- Advanced employee attrition analysis.
- Predictive analytics using Machine Learning.
- Department-wise performance comparison.
- Automated data quality monitoring.
- Integration with larger HR datasets.

---

## ⚠️ Dataset Disclaimer

This project uses simulated HR employee data created for educational and practical learning purposes.

The dataset does not contain actual employee records or confidential organizational information.

---

## 👨‍💻 Developer

<div align="center">

### Lakshay Kundariya

**BCA – Data Science**

Apex University, Jaipur

[![GitHub](https://img.shields.io/badge/GitHub-Lakshay14ru-181717?logo=github&logoColor=white)](https://github.com/Lakshay14ru)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lakshay-kundariya/)

<br>

**Week 1 – HR Data Collection & Preparation Project**

⭐ If you find this project useful, consider giving the repository a star!

</div>