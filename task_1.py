from pathlib import Path
import pandas as pd

source = Path(
    r"C:\Users\Dell\Desktop\Training\Python_training"
    r"\14-10-2026\task_4\employees.csv"
)

output_folder = Path("outputs")
output_folder.mkdir(exist_ok=True)

df = pd.read_csv(source)

df.head()

print("Shape:", df.shape)
print("\nData types:")
print(df.dtypes)
print("\nMissing values per column:")
print(df.isna().sum())
print("\nExact duplicate rows:", df.duplicated().sum())

rows_before = len(df)
missing_before = int(df.isna().sum().sum())
duplicates_before = int(df.duplicated().sum())

print(rows_before, missing_before, duplicates_before)

# Convert employee ID and salary to numeric types.
df["id"] = pd.to_numeric(df["id"], errors="coerce").astype("Int64")
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")

# Remove extra spaces and standardize capitalization.
for column in ["name", "department", "city"]:
    df[column] = df[column].astype("string").str.strip().str.title()

df.dtypes

df = df.drop_duplicates().reset_index(drop=True)

q1 = df["salary"].quantile(0.25)
q3 = df["salary"].quantile(0.75)
iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

outliers = df[
    (df["salary"] < lower_bound) |
    (df["salary"] > upper_bound)
]

print("IQR bounds:", lower_bound, "to", upper_bound)
print("Outlier rows:")
print(outliers)

summary = pd.DataFrame([
    {"Metric": "Rows", "Before": rows_before, "After": len(df)},
    {
        "Metric": "Missing values (cell count)",
        "Before": missing_before,
        "After": int(df.isna().sum().sum()),
    },
    {
        "Metric": "Duplicate rows",
        "Before": duplicates_before,
        "After": int(df.duplicated().sum()),
    },
])

summary

df.to_csv(output_folder / "clean_data.csv", index=False)
summary.to_csv(output_folder / "before_after_summary.csv", index=False)

print("Saved cleaned data and summary in:", output_folder.resolve())