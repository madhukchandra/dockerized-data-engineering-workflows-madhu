
-- Project: Dockerized Data Engineering Workflows
-- Exercise: 01 - PostgreSQL with Docker
-- Script: 02_validate_tblnorthwind.sql
-- Purpose: Validate imported Northwind sample records

-- 1.a. Record count and uniqueness checks

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT order_id) AS distinct_orders,
    COUNT(DISTINCT customer_id) AS distinct_customers,
    COUNT(DISTINCT product_id) AS distinct_products
FROM public.tblnorthwind;

-- 1.b. Orders containing multiple line items

SELECT
    order_id,
    COUNT(*) AS line_items
FROM public.tblnorthwind
GROUP BY order_id
HAVING COUNT(*) > 1
ORDER BY order_id;


-- 2. Critical field completeness checks

SELECT
    COUNT(*) AS total_records,
    COUNT(*) FILTER (WHERE order_id IS NULL) AS missing_order_ids,
    COUNT(*) FILTER (WHERE customer_id IS NULL) AS missing_customer_ids,
    COUNT(*) FILTER (WHERE product_id IS NULL) AS missing_product_ids,
    COUNT(*) FILTER (WHERE order_date IS NULL) AS missing_order_dates,
    COUNT(*) FILTER (WHERE unit_price IS NULL) AS missing_unit_prices
FROM public.tblnorthwind;


-- 3. Numeric business-rule validation

SELECT
    COUNT(*) FILTER (WHERE quantity <= 0) AS invalid_quantities,
    COUNT(*) FILTER (WHERE unit_price < 0) AS invalid_unit_prices,
    COUNT(*) FILTER (WHERE discount < 0 OR discount > 1) AS invalid_discounts,
    COUNT(*) FILTER (WHERE freight < 0) AS invalid_freight
FROM public.tblnorthwind;


-- 4. Date consistency validation

SELECT
    COUNT(*) FILTER (
        WHERE required_date < order_date
    ) AS invalid_required_dates,
    COUNT(*) FILTER (
        WHERE shipped_date < order_date
    ) AS invalid_shipped_dates
FROM public.tblnorthwind;


-- 5. Inspect imported records

SELECT
    order_id,
    customer_id,
    order_date,
    product_name,
    quantity,
    unit_price,
    discount,
    company_name
FROM public.tblnorthwind
ORDER BY order_id;
