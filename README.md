# HR Data Collection, Cleaning, Validation & Analysis

A Python-based data preparation project focused on collecting, inspecting, cleaning, validating, and analyzing HR employee data.

## Project Overview

This project demonstrates a complete HR data preparation workflow using Python. A simulated HR dataset was created with intentional data quality issues to practice real-world data cleaning and validation techniques.

The project transforms an initially inconsistent dataset into a clean, structured, and analysis-ready dataset.

## Project Objectives

- Generate and inspect an HR employee dataset.
- Identify missing values, duplicate records, and inconsistent data.
- Perform data cleaning and preprocessing using Pandas.
- Validate the cleaned dataset through automated checks.
- Generate statistical summaries and visualizations.
- Document the complete data preparation process.

## Project Structure

```text
Week_1_HR_Data_Preparation/
│
├── dataset/
│   ├── original_hr_dataset.csv
│   ├── cleaned_hr_dataset.csv
│   ├── cleaning_summary.csv
│   ├── validation_results.csv
│   └── hr_statistical_summary.csv
│
├── notebook/
│   └── HR_Data_Cleaning_and_Validation.ipynb
│
├── report/
│   └── Week_1_HR_Data_Preparation_Report.docx
│
└── scripts/
    ├── generate_hr_dataset.py
    ├── inspect_hr_dataset.py
    ├── clean_hr_dataset.py
    └── validate_hr_dataset.py
```

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

## Data Cleaning Process

The following operations were performed:

1. Dataset inspection and exploration.
2. Identification and handling of missing values.
3. Removal of duplicate records.
4. Correction of inconsistent and invalid data.
5. Data type validation.
6. Preparation of the final cleaned dataset.

## Validation Results

| Metric | Result |
|---|---:|
| Initial records | 510 |
| Final records | 500 |
| Duplicate records removed | 10 |
| Initial missing cells | 61 |
| Missing cells after cleaning | 0 |
| Validation checks passed | 19/19 |
| Validation checks failed | 0 |

## Statistical Analysis

The project includes:
- Employee distribution by department.
- Employee attrition analysis.
- Average salary by department.
- Employee age and experience analysis.
- Performance rating and job satisfaction summaries.

## How to Run

**1. Clone the repository**

```bash
git clone https://github.com/Lakshay14ru/Week_1_HR_Data_Preparation.git
```

**2. Navigate to the project directory**

```bash
cd Week_1_HR_Data_Preparation
```

**3. Install required libraries**

```bash
py -3.13 -m pip install pandas numpy matplotlib seaborn jupyter
```

**4. Run the Python scripts**

Execute the scripts from the project root directory in the following order:

```bash
py -3.13 scripts/generate_hr_dataset.py
py -3.13 scripts/inspect_hr_dataset.py
py -3.13 scripts/clean_hr_dataset.py
py -3.13 scripts/validate_hr_dataset.py
```

**5. Explore the notebook**

Open `notebook/HR_Data_Cleaning_and_Validation.ipynb` in VS Code or Jupyter Notebook to explore the analysis and visualizations.

## Project Report

The detailed project report is available in the `report/` folder.

## Dataset Disclaimer

This project uses simulated HR employee data created for educational and practical learning purposes. It does not contain actual employee records or confidential organizational information.

## Author

**Lakshay Kundariya**

BCA – Data Science

GitHub: https://github.com/Lakshay14ru

LinkedIn: https://www.linkedin.com/in/lakshay-kundariya/

---

*Week 1 – HR Data Collection and Preparation Project*