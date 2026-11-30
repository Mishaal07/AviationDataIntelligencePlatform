
from pathlib import Path
import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

# 1. Locate the project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# 2. Load database credentials from .env
load_dotenv(PROJECT_DIR / ".env")

# 3. Locate the cleaned dataset
DATA_PATH = PROJECT_DIR / "data" / "processed" / "flights_cleaned.csv"

# 4. Read database settings
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "aviation_analytics")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD")

if not DB_PASSWORD:
    raise ValueError("DB_PASSWORD is missing from your .env file.")

if not DATA_PATH.exists():
    raise FileNotFoundError(f"Cleaned dataset not found: {DATA_PATH}")

# 5. Build the database connection safely
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME,
)

engine = create_engine(DATABASE_URL)

try:
    # 6. Read the cleaned CSV
    print("Loading cleaned flight data...")
    df = pd.read_csv(DATA_PATH, low_memory=False)

    print(f"Rows to load: {len(df):,}")
    print(f"Columns to load: {len(df.columns)}")

    # 7. Load records into PostgreSQL in batches
    print("Writing data to PostgreSQL...")

    df.to_sql(
        name="flights",
        con=engine,
        schema="public",
        if_exists="replace",
        index=False,
        chunksize=1_000,
        method="multi",
    )

    print("\nData loaded successfully!")
    print(f"Rows loaded: {len(df):,}")
    print("Table: public.flights")

except Exception as error:
    print("\n--- DATA LOADING FAILED ---")
    print(f"Error type: {type(error).__name__}")
    print(f"Error details: {str(error)[:2000]}")

finally:
    engine.dispose()
