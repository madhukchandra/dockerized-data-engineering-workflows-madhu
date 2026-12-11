-- Project: Dockerized Data Engineering Workflows
-- Exercise: 04 - Docker PostgreSQL Data Ingestion
-- Purpose: Validate the ingested Northwind dataset.

-- 1. Record and dimension counts
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT order_id) AS distinct_orders,
    COUNT(DISTINCT customer_id) AS distinct_customers,
    COUNT(DISTINCT product_id) AS distinct_products,
    COUNT(DISTINCT (order_id, product_id)) AS unique_order_product_pairs
FROM public.tblnorthwind;

-- 2. Check for NULL values in critical columns
SELECT
    COUNT(*) FILTER (WHERE order_id IS NULL) AS null_order_ids,
    COUNT(*) FILTER (WHERE customer_id IS NULL) AS null_customer_ids,
    COUNT(*) FILTER (WHERE product_id IS NULL) AS null_product_ids,
    COUNT(*) FILTER (WHERE order_date IS NULL) AS null_order_dates,
    COUNT(*) FILTER (WHERE unit_price IS NULL) AS null_unit_prices
FROM public.tblnorthwind;

-- 3. Check numeric business rules
SELECT
    COUNT(*) FILTER (WHERE quantity <= 0) AS invalid_quantities,
    COUNT(*) FILTER (WHERE unit_price < 0) AS negative_unit_prices,
    COUNT(*) FILTER (WHERE discount < 0 OR discount > 1) AS invalid_discounts,
    COUNT(*) FILTER (WHERE freight < 0) AS negative_freight
FROM public.tblnorthwind;

-- 4. Check the Boolean source-field conversion
SELECT
    discontinued,
    COUNT(*) AS product_records
FROM public.tblnorthwind
GROUP BY discontinued
ORDER BY discontinued;

-- 5. Inspect shipment dates
SELECT
    COUNT(*) FILTER (
        WHERE shipped_date > required_date
    ) AS late_shipped_records,
    COUNT(*) FILTER (
        WHERE shipped_date < order_date
    ) AS invalid_shipment_dates
FROM public.tblnorthwind;

-- 6. Inspect representative records
SELECT
    order_id,
    customer_id,
    order_date,
    product_id,
    product_name,
    quantity,
    unit_price,
    discount,
    discontinued
FROM public.tblnorthwind
ORDER BY order_id, product_id
LIMIT 10;

