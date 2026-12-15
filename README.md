# Task 1: Employee Data Cleaning

## Project overview

This task cleans and checks the employee dataset, standardizes its data types and text, checks for duplicate records and salary outliers, and saves a cleaned CSV with a before/after summary.

## Input data

The source file is `employees.csv`. It contains 8 employee records and these columns: `id`, `name`, `department`, `salary`, and `city`.

## Cleaning decisions

| Column | Action | Reason |
|---|---|---|
| `id` | Convert to integer; leave and flag if missing | Employee identifier. Do not invent an ID. No missing values were found. |
| `name` | Trim whitespace and standardize capitalization; leave and flag if missing | Keeps names consistently formatted. A missing name should be checked, not guessed. |
| `department` | Trim whitespace and standardize capitalization; leave and flag if missing | Keeps department labels consistent. No missing values were found. |
| `salary` | Convert to numeric; leave and flag if missing | Supports numeric analysis. No missing values were found, so no median imputation was needed. |
| `city` | Trim whitespace and standardize capitalization; leave and flag if missing | Keeps city labels consistent. No missing values were found. |

No rows were dropped for missing data because the dataset contained no missing cells. Exact duplicate rows were checked and none were found.

## Outlier review

Salary outliers were checked using the 1.5×IQR rule. The lower and upper bounds were 13,500 and 103,500. No salaries fell outside these bounds, so no salary records were removed or changed.

## Before and after

| Measure | Before | After |
|---|---:|---:|
| Rows | 8 | 8 |
| Missing values (cell count) | 0 | 0 |
| Exact duplicate rows | 0 | 0 |

## Output files

- `outputs/clean_data.csv` — cleaned employee records.
- `outputs/before_after_summary.csv` — row, missing-value, and duplicate counts before and after cleaning.

## Run the script

From the Task 1 folder, run:

```powershell
py task_1.py
```

The script requires Python and pandas. Make sure the source path in `task_1.py` points to the location of `employees.csv` on your computer.
