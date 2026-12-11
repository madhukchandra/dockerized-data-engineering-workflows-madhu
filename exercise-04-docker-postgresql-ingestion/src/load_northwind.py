
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text


PROJECT_DIR = Path(__file__).resolve().parents[1]
REPOSITORY_DIR = PROJECT_DIR.parent

load_dotenv(PROJECT_DIR / ".env")

CSV_FILE = REPOSITORY_DIR / "raw_data" / "northwind_utf8.csv"

COLUMN_MAPPING = {
    "orderID": "order_id",
    "customerID": "customer_id",
    "employeeID": "employee_id",
    "orderDate": "order_date",
    "requiredDate": "required_date",
    "shippedDate": "shipped_date",
    "shipVia": "ship_via",
    "Freight": "freight",
    "productID": "product_id",
    "unitPrice": "unit_price",
    "quantity": "quantity",
    "discount": "discount",
    "companyName": "company_name",
    "contactName": "contact_name",
    "contactTitle": "contact_title",
    "employees.lastName": "employee_last_name",
    "employees.firstName": "employee_first_name",
    "employees.title": "employee_title",
    "productName": "product_name",
    "supplierID": "supplier_id",
    "categoryID": "category_id",
    "quantityPerUnit": "quantity_per_unit",
    "unitPrice.1": "product_unit_price",
    "unitsInStock": "units_in_stock",
    "unitsOnOrder": "units_on_order",
    "reorderLevel": "reorder_level",
    "discontinued": "discontinued",
    "categoryName": "category_name",
    "suppliers.companyName": "supplier_company_name",
    "suppliers.contactName": "supplier_contact_name",
    "suppliers.contactTitle": "supplier_contact_title",
}


def create_database_engine():
    database_url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST"),
        port=int(os.getenv("POSTGRES_PORT", "5434")),
        database=os.getenv("POSTGRES_DB"),
    )

    return create_engine(database_url, pool_pre_ping=True)


def prepare_dataframe():
    if not CSV_FILE.exists():
        raise FileNotFoundError(f"Source CSV not found: {CSV_FILE}")

    dataframe = pd.read_csv(CSV_FILE)

    missing_columns = set(COLUMN_MAPPING) - set(dataframe.columns)
    unexpected_columns = set(dataframe.columns) - set(COLUMN_MAPPING)

    if missing_columns or unexpected_columns:
        raise ValueError(
            f"CSV schema mismatch. Missing: {sorted(missing_columns)}; "
            f"Unexpected: {sorted(unexpected_columns)}"
        )

    dataframe = dataframe.rename(columns=COLUMN_MAPPING)

    date_columns = ["order_date", "required_date", "shipped_date"]

    for column in date_columns:
        dataframe[column] = pd.to_datetime(
            dataframe[column], errors="raise"
        ).dt.date

    dataframe["discontinued"] = dataframe["discontinued"].astype(bool)

    return dataframe


def main():
    dataframe = prepare_dataframe()
    engine = create_database_engine()

    try:
        with engine.begin() as connection:
            connection.execute(
                text("TRUNCATE TABLE public.tblnorthwind")
            )

            dataframe.to_sql(
                name="tblnorthwind",
                con=connection,
                schema="public",
                if_exists="append",
                index=False,
                chunksize=250,
                method="multi",
            )

            loaded_count = connection.execute(
                text("SELECT COUNT(*) FROM public.tblnorthwind")
            ).scalar_one()

        print("Northwind data ingestion completed successfully.")
        print(f"Source records: {len(dataframe)}")
        print(f"Records loaded: {loaded_count}")
        print(f"Target table: public.tblnorthwind")

    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
