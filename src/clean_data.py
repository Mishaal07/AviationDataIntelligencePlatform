
from pathlib import Path
import pandas as pd

# Find the main project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Locate the raw flight dataset
DATA_PATH = PROJECT_DIR / "data" / "raw" / "T_ONTIME_REPORTING.csv"

# Load the raw data
print("Loading flight data...")
df = pd.read_csv(DATA_PATH, low_memory=False)

print(f"Original rows: {len(df):,}")
print(f"Original columns: {len(df.columns)}")

# Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
)

print("\nColumn names standardized.")
print(df.columns.tolist())


# Convert flight date to a proper date format
df["fl_date"] = pd.to_datetime(df["fl_date"], errors="coerce")

print("\n--- Flight Date Check ---")
print(f"Date data type: {df['fl_date'].dtype}")
print(f"Missing flight dates: {df['fl_date'].isna().sum():,}")


# Check important numeric columns
numeric_columns = [
    "dep_delay",
    "arr_delay",
    "distance",
    "cancelled",
    "diverted"
]

print("\n--- Numeric Column Data Types ---")
print(df[numeric_columns].dtypes)


# Save the cleaned dataset
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = OUTPUT_DIR / "flights_cleaned.csv"

df.to_csv(OUTPUT_PATH, index=False)

print(f"\nCleaned dataset saved to: {OUTPUT_PATH}")
print(f"Rows saved: {len(df):,}")
