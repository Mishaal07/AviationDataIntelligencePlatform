
from pathlib import Path
import pandas as pd

# Find the main project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Locate the raw flight dataset
DATA_PATH = PROJECT_DIR / "data" / "raw" / "T_ONTIME_REPORTING.csv"

print("Loading flight data...")

# Read the CSV into a Pandas DataFrame
df = pd.read_csv(DATA_PATH, low_memory=False)

# 1. Dataset dimensions
print("\n--- Dataset Shape ---")
print(f"Rows: {df.shape[0]:,}")
print(f"Columns: {df.shape[1]}")

# 2. Column names
print("\n--- Column Names ---")
print(df.columns.tolist())

# 3. Preview the data
print("\n--- First 5 Rows ---")
print(df.head().to_string())

# 4. Data types
print("\n--- Data Types ---")
print(df.dtypes.to_string())

# 5. Missing values
print("\n--- Top 15 Columns by Missing Values ---")
print(
    df.isnull()
    .sum()
    .sort_values(ascending=False)
    .head(15)
    .to_string()
)

# --- Check for Duplicate Rows ---

print("\n--- Duplicate Rows ---")
print(f"Duplicate rows: {df.duplicated().sum():,}")