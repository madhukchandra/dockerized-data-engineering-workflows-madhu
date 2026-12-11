
-- Project: Dockerized Data Engineering Workflows
-- Exercise: 04 - Docker PostgreSQL Data Ingestion
-- Purpose: Create a typed Northwind order-detail table.

CREATE TABLE IF NOT EXISTS public.tblnorthwind (
    order_id                 INTEGER NOT NULL,
    customer_id              VARCHAR(10) NOT NULL,
    employee_id              INTEGER NOT NULL,
    order_date                DATE NOT NULL,
    required_date             DATE NOT NULL,
    shipped_date              DATE NOT NULL,
    ship_via                  INTEGER NOT NULL,
    freight                   NUMERIC(10, 2) NOT NULL,
    product_id                INTEGER NOT NULL,
    unit_price                NUMERIC(10, 2) NOT NULL,
    quantity                  INTEGER NOT NULL,
    discount                  NUMERIC(5, 4) NOT NULL,
    company_name              TEXT NOT NULL,
    contact_name              TEXT NOT NULL,
    contact_title             TEXT NOT NULL,
    employee_last_name       TEXT NOT NULL,
    employee_first_name      TEXT NOT NULL,
    employee_title           TEXT NOT NULL,
    product_name              TEXT NOT NULL,
    supplier_id               INTEGER NOT NULL,
    category_id               INTEGER NOT NULL,
    quantity_per_unit         TEXT NOT NULL,
    product_unit_price        NUMERIC(10, 2) NOT NULL,
    units_in_stock            INTEGER NOT NULL,
    units_on_order            INTEGER NOT NULL,
    reorder_level             INTEGER NOT NULL,
    discontinued              BOOLEAN NOT NULL,
    category_name             TEXT NOT NULL,
    supplier_company_name    TEXT NOT NULL,
    supplier_contact_name    TEXT NOT NULL,
    supplier_contact_title   TEXT NOT NULL,

    CONSTRAINT pk_tblnorthwind
        PRIMARY KEY (order_id, product_id),

    CONSTRAINT chk_tblnorthwind_quantity
        CHECK (quantity > 0),

    CONSTRAINT chk_tblnorthwind_discount
        CHECK (discount >= 0 AND discount <= 1),

    CONSTRAINT chk_tblnorthwind_freight
        CHECK (freight >= 0),

    CONSTRAINT chk_tblnorthwind_dates
        CHECK (
            required_date >= order_date
            AND shipped_date >= order_date
        )
);
