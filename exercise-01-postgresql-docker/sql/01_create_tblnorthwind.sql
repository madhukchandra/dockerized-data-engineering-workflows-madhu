-- Project: Dockerized Data Engineering Workflows
-- Exercise: 01 - PostgreSQL with Docker
-- Purpose: Create a table for the Northwind denormalized dataset

CREATE TABLE IF NOT EXISTS public.tblnorthwind (
    order_id                 INTEGER,
    customer_id              VARCHAR(10),
    employee_id              INTEGER,
    order_date               DATE,
    required_date            DATE,
    shipped_date             DATE,
    ship_via                 INTEGER,
    freight                  NUMERIC(10, 2),
    product_id               INTEGER,
    unit_price               NUMERIC(10, 2),
    quantity                 INTEGER,
    discount                 NUMERIC(5, 4),
    company_name             TEXT,
    contact_name             TEXT,
    contact_title            TEXT,
    employee_last_name       TEXT,
    employee_first_name      TEXT,
    employee_title           TEXT,
    product_name             TEXT,
    supplier_id              INTEGER,
    category_id              INTEGER,
    quantity_per_unit        TEXT,
    product_unit_price       NUMERIC(10, 2),
    units_in_stock           INTEGER,
    units_on_order           INTEGER,
    reorder_level            INTEGER,
    discontinued             BOOLEAN,
    category_name            TEXT,
    supplier_company_name    TEXT,
    supplier_contact_name    TEXT,
    supplier_contact_title   TEXT
);

