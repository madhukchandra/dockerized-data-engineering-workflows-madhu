-- Project: Dockerized Data Engineering Workflows
-- Exercise: 03 - SQLAlchemy and Pandas
-- Purpose: Independently validate Pandas analysis results.

-- 1. Source dataset dimensions and distinct entities.
SELECT
    COUNT(*) AS source_records,
    COUNT(DISTINCT customerid) AS distinct_customers,
    COUNT(DISTINCT productid) AS distinct_products,
    COUNT(DISTINCT categoryname) AS distinct_categories
FROM northwind.tbl_northwind;


-- 2. Maximum number of distinct orders handled by one customer.
SELECT MAX(total_orders) AS maximum_customer_orders
FROM (
    SELECT
        customerid,
        COUNT(DISTINCT orderid) AS total_orders
    FROM northwind.tbl_northwind
    GROUP BY customerid
) AS customer_orders;


-- 3. Highest-revenue product.
SELECT
    productid,
    productname,
    SUM(unitprice * quantity) AS total_revenue
FROM northwind.tbl_northwind
GROUP BY productid, productname
ORDER BY total_revenue DESC
LIMIT 1;


-- 4. Number of employees with more than 50 distinct orders.
SELECT COUNT(*) AS employees_over_50_orders
FROM (
    SELECT
        employeeid,
        COUNT(DISTINCT orderid) AS total_orders
    FROM northwind.tbl_northwind
    GROUP BY employeeid
    HAVING COUNT(DISTINCT orderid) > 50
) AS employee_orders;


-- 5. Number of distinct late-shipped orders.
SELECT
    COUNT(DISTINCT orderid) AS late_shipped_orders
FROM northwind.tbl_northwind
WHERE shippeddate IS NOT NULL
  AND shippeddate > requireddate;
