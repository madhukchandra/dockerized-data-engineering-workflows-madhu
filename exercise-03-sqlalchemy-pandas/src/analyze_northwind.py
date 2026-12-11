
import os
from pathlib import Path

import pandas as pd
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
    try:
        with engine.connect() as connection:
            # Load the source table into a Pandas DataFrame.
            dataframe = pd.read_sql(
                text("SELECT * FROM northwind.tbl_northwind"),
                connection,
            )

        print(f"\nSource records loaded: {len(dataframe)}")
        print(f"DataFrame dimensions: {dataframe.shape}")

        # 1. Count distinct orders handled for each customer.
        orders_per_customer = (
            dataframe.groupby("customerid")["orderid"]
            .nunique()
            .sort_values(ascending=False)
            .reset_index(name="total_orders")
        )

        print("\n1. TOTAL ORDERS BY CUSTOMER")
        print(orders_per_customer.to_string(index=False))

        # 2. Calculate revenue by product.
        # Revenue = unitprice * quantity.
        dataframe["line_revenue"] = (
            dataframe["unitprice"] * dataframe["quantity"]
        )

        revenue_per_product = (
            dataframe.groupby(
                ["productid", "productname"],
                as_index=False,
            )["line_revenue"]
            .sum()
            .sort_values("line_revenue", ascending=False)
        )

        print("\n2. TOTAL REVENUE BY PRODUCT")
        print(revenue_per_product.to_string(index=False))

        # 3. Calculate average discount by category.
        average_discount = (
            dataframe.groupby("categoryname", as_index=False)["discount"]
            .mean()
            .sort_values("discount", ascending=False)
        )

        print("\n3. AVERAGE DISCOUNT BY CATEGORY")
        print(average_discount.to_string(index=False))

        # 4. Identify employees who handled more than 50 distinct orders.
        employee_orders = (
            dataframe.groupby(
                ["employeeid", "lastname", "firstname"],
                as_index=False,
            )["orderid"]
            .nunique()
            .rename(columns={"orderid": "total_orders"})
        )

        employees_over_50 = (
            employee_orders.loc[employee_orders["total_orders"] > 50]
            .sort_values("total_orders", ascending=False)
        )

        print("\n4. EMPLOYEES WITH MORE THAN 50 ORDERS")
        if employees_over_50.empty:
            print("No employees met this condition.")
        else:
            print(employees_over_50.to_string(index=False))

        # 5. Identify orders shipped after their required dates.
        late_shipments = (
            dataframe.loc[
                dataframe["shippeddate"].notna()
                & (dataframe["shippeddate"] > dataframe["requireddate"]),
                [
                    "orderid",
                    "customerid",
                    "orderdate",
                    "requireddate",
                    "shippeddate",
                ],
            ]
            .drop_duplicates(subset=["orderid"])
            .sort_values("orderid")
        )

        print("\n5. LATE SHIPMENTS")
        print(f"Orders shipped late: {len(late_shipments)}")
        if late_shipments.empty:
            print("No late shipments found.")
        else:
            print(late_shipments.to_string(index=False))

    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
