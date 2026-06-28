import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

from pipeline_logger import setup_logger


# =========================================================
# LOGGER CONFIGURATION
# =========================================================

logger = setup_logger(
    "ingestion_logger_v2",
    "logs/ingestion_v2_log.txt"
)

logger.info("\n" + "=" * 60)
logger.info("PROMPTSPHERE AI V2 INGESTION STARTED")
logger.info("=" * 60)


# =========================================================
# LOAD ENVIRONMENT VARIABLES
# =========================================================

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

logger.info(
    "Environment variables loaded successfully."
)


# =========================================================
# DATABASE CONNECTION STRING
# =========================================================

DATABASE_URL = (
    f"postgresql+psycopg2://"
    f"{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    f"?sslmode=require"
)

logger.info(
    "Database connection URL created."
)


# =========================================================
# CREATE SQLALCHEMY ENGINE
# =========================================================

try:

    engine = create_engine(
        DATABASE_URL
    )

    logger.info(
        "PostgreSQL engine created successfully."
    )

except Exception as e:

    logger.error(
        f"Failed to create database engine: {e}"
    )

    raise


# =========================================================
# READ CSV FILE
# =========================================================

csv_path = (
    "data/raw/promptsphere_ai_v2.csv"
)

try:

    logger.info(
        f"Reading CSV file from: {csv_path}"
    )

    df = pd.read_csv(
        csv_path
    )

    logger.info(
        f"CSV loaded successfully with shape: {df.shape}"
    )

except Exception as e:

    logger.error(
        f"Failed to read CSV file: {e}"
    )

    raise


# =========================================================
# DATE CONVERSIONS
# =========================================================

logger.info(
    "Converting date columns."
)

date_columns = [

    "signup_date",

    "session_date",

    "last_active_date",

    "event_timestamp"

]

for col in date_columns:

    if col in df.columns:

        df[col] = pd.to_datetime(
            df[col]
        )

logger.info(
    "Date conversion completed."
)


# =========================================================
# DATA VALIDATION
# =========================================================

logger.info(
    "Starting data validation checks."
)

null_count = (
    df.isnull()
      .sum()
      .sum()
)

duplicate_rows = (
    df.duplicated()
      .sum()
)

duplicate_sessions = (
    df["session_id"]
      .duplicated()
      .sum()
)

unique_users = (
    df["user_id"]
      .nunique()
)

unique_sessions = (
    df["session_id"]
      .nunique()
)

logger.info(
    f"Total Null Values: {null_count}"
)

logger.info(
    f"Duplicate Rows: {duplicate_rows}"
)

logger.info(
    f"Duplicate Session IDs: {duplicate_sessions}"
)

logger.info(
    f"Unique Users: {unique_users}"
)

logger.info(
    f"Unique Sessions: {unique_sessions}"
)

logger.info(
    "Data validation completed."
)


# =========================================================
# LOAD DATA INTO POSTGRESQL
# =========================================================

table_name = (
    "raw_promptsphere_ai_usage"
)

try:

    logger.info(
        f"Loading data into table: {table_name}"
    )

    df.to_sql(

        table_name,

        engine,

        if_exists="replace",

        index=False,

        method="multi",

        chunksize=5000

    )

    logger.info(
        "Data loaded successfully."
    )

except Exception as e:

    logger.error(
        f"Failed to load data: {e}"
    )

    raise


# =========================================================
# POST LOAD VALIDATION
# =========================================================

try:

    row_count_query = f"""

    SELECT COUNT(*)
    FROM {table_name}

    """

    result = pd.read_sql(
        row_count_query,
        engine
    )

    logger.info(
        f"Rows in PostgreSQL: {result.iloc[0,0]}"
    )

except Exception as e:

    logger.error(
        f"Validation query failed: {e}"
    )


# =========================================================
# FINAL LOGGING
# =========================================================

logger.info(
    "PROMPTSPHERE AI V2 INGESTION COMPLETED."
)

logger.info(
    f"Rows Inserted: {len(df)}"
)

logger.info(
    f"Columns Inserted: {len(df.columns)}"
)

logger.info(
    f"Table Name: {table_name}"
)


# =========================================================
# TERMINAL OUTPUT
# =========================================================

print("\n====================================")
print("PROMPTSPHERE AI V2 INGESTION SUCCESSFUL")
print("====================================")

print(f"\nTable Loaded: {table_name}")

print(f"\nRows Inserted: {len(df):,}")

print(f"\nUnique Users: {unique_users:,}")

print(f"\nUnique Sessions: {unique_sessions:,}")

print(
    "\nData successfully loaded into PostgreSQL."
)