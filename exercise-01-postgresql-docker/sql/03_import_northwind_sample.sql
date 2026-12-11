-- Project: Dockerized Data Engineering Workflows
-- Exercise: 01 - PostgreSQL with Docker
-- Script: 03_import_northwind_sample.sql
-- Purpose: Import the Northwind sample CSV into PostgreSQL

\copy public.tblnorthwind (
    order_id,
    customer_id,
    employee_id,
    order_date,
    required_date,
    shipped_date,
    ship_via,
    freight,
    product_id,
    unit_price,
    quantity,
    discount,
    company_name,
    contact_name,
    contact_title,
    employee_last_name,
    employee_first_name,
    employee_title,
    product_name,
    supplier_id,
    category_id,
    quantity_per_unit,
    product_unit_price,
    units_in_stock,
    units_on_order,
    reorder_level,
    discontinued,
    category_name,
    supplier_company_name,
    supplier_contact_name,
    supplier_contact_title
)
FROM '/tmp/northwind_sample.csv'
WITH (FORMAT CSV, HEADER TRUE);

