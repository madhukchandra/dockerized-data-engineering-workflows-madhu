
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text


# Load environment variables from the Exercise 3 directory.
PROJECT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_DIR / ".env")

# Build the database connection URL securely.
database_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME"),
)

engine = create_engine(database_url, pool_pre_ping=True)

try:
    with engine.connect() as connection:
        version = connection.execute(
            text("SELECT version();")
        ).scalar_one()

        record_count = connection.execute(
            text("SELECT COUNT(*) FROM northwind.tbl_northwind;")
        ).scalar_one()

        print("Database connection successful.")
        print(f"Database: {os.getenv('DB_NAME')}")
        print(f"PostgreSQL version: {version}")
        print(f"Records in northwind.tbl_northwind: {record_count}")

finally:
    engine.dispose()
