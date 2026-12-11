
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import (
    Column,
    Integer,
    MetaData,
    String,
    Table,
    URL,
    create_engine,
    insert,
    select,
)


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

# Define the table in the isolated exercise schema.
metadata = MetaData(schema="docker_learning")

users = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String(100), nullable=False),
    Column("email", String(255), nullable=False, unique=True),
)

try:
    # Create the table if it does not already exist.
    metadata.create_all(engine)

    # Insert sample users only if the table is empty.
    with engine.begin() as connection:
        existing_users = connection.execute(
            select(users.c.id).limit(1)
        ).first()

        if existing_users is None:
            sample_users = [
                {"name": "Alice Johnson", "email": "alice@example.com"},
                {"name": "Bob Smith", "email": "bob@example.com"},
                {"name": "Carol Davis", "email": "carol@example.com"},
            ]

            connection.execute(insert(users), sample_users)

        # Retrieve and display all records.
        records = connection.execute(
            select(users).order_by(users.c.id)
        ).fetchall()

        print("Users table records:")
        for record in records:
            print(record)

finally:
    engine.dispose()
