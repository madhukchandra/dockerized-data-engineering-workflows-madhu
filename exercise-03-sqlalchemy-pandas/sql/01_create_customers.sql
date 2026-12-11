
-- Project: Dockerized Data Engineering Workflows
-- Exercise: 03 - SQLAlchemy and Pandas
-- Purpose: Create an isolated schema and customers table.

-- Create a dedicated schema for this exercise.
CREATE SCHEMA IF NOT EXISTS docker_learning;

-- Create a distinct customer table from the Week 2 source data.
CREATE TABLE IF NOT EXISTS docker_learning.customers AS
SELECT DISTINCT
    customerid,
    companyname,
    contactname,
    contacttitle
FROM northwind.tbl_northwind;

-- Verify the customer records.
SELECT
    COUNT(*) AS total_customers,
    COUNT(DISTINCT customerid) AS distinct_customer_ids
FROM docker_learning.customers;
