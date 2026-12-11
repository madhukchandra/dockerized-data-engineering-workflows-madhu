
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text


# Load database configuration.
PROJECT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_DIR / ".env")

database_url = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME"),
)

engine = create_engine(database_url, pool_pre_ping=True)


def main():
    sql_file = PROJECT_DIR / "sql" / "01_create_customers.sql"
    sql_script = sql_file.read_text(encoding="utf-8")

    try:
        with engine.begin() as connection:
            for statement in sql_script.split(";"):
                if statement.strip():
                    result = connection.execute(text(statement))

                    if result.returns_rows:
                        for row in result.fetchall():
                            print(f"Customer table validation: {row}")

        print("Customer table setup completed successfully.")

    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
