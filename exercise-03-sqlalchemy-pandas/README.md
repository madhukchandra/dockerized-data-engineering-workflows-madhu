# Exercise 03 — SQLAlchemy, PostgreSQL and Pandas

## Overview

This exercise demonstrates how to connect Python to PostgreSQL using SQLAlchemy, retrieve relational data into Pandas, and perform analytical operations on the Northwind dataset.

The application connects to the existing `training` database from the Week 2 project. It reads the source table `northwind.tbl_northwind` and performs customer, product, category, employee and shipment analysis.

Exercise-created tables are stored in a dedicated `docker_learning` schema to avoid modifying existing Week 2 objects.

## Objectives

- Establish a PostgreSQL connection using SQLAlchemy.
- Retrieve the PostgreSQL server version and source record count.
- Create and query a users table using SQLAlchemy.
- Create a separate customers table from the Northwind source data.
- Load PostgreSQL data into a Pandas DataFrame.
- Perform business analysis using Pandas.
- Independently validate analytical results using SQL.

## Technologies

- Python 3.13
- PostgreSQL 18.6
- SQLAlchemy 2.0
- Pandas 3.1
- psycopg2
- python-dotenv

## Project structure

```text
exercise-03-sqlalchemy-pandas/
├── documentation/
│   ├── 01_source_data_validation.png
│   ├── 02_sqlalchemy_connection.png
│   ├── 03_sqlalchemy_users_table.png
│   ├── 04_pandas_analysis_1.png
│   ├── 04_pandas_analysis_2.png
│   ├── 04_pandas_analysis_3.png
│   ├── 05_sql_independent_validation_1.png
│   ├── 05_sql_independent_validation_2.png
│   ├── 05_sql_independent_validation_3.png
│   ├── 05_sql_independent_validation_4.png
│   └── 05_sql_independent_validation_5.png
├── sql/
│   ├── 01_create_customers.sql
│   └── 02_validate_analysis.sql
├── src/
│   ├── test_connection.py
│   ├── create_users.py
│   ├── setup_tables.py
│   └── analyze_northwind.py
├── .env.example
├── requirements.txt
└── README.md
```

The actual `.env` file and `.venv/` directory are intentionally excluded from version control.

## Database configuration

The application connects to the existing PostgreSQL `training` database.

Create a local `.env` file in this exercise directory using `.env.example` as a template:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=training
DB_USER=your_postgresql_username
DB_PASSWORD=your_postgresql_password
```

Replace the example credentials with your own local PostgreSQL credentials.

The application loads these variables using `python-dotenv`. SQLAlchemy's `URL.create()` handles the connection URL without manually exposing or assembling the password.

**Security:** Never commit `.env` or real database credentials.

## Environment setup

Run these commands from the repository root:

```bash
python3 -m venv exercise-03-sqlalchemy-pandas/.venv
```

Install the dependencies:

```bash
exercise-03-sqlalchemy-pandas/.venv/bin/python -m pip install -r exercise-03-sqlalchemy-pandas/requirements.txt
```

## Execution

All commands below are run from the repository root.

### 1. Test the database connection

```bash
exercise-03-sqlalchemy-pandas/.venv/bin/python exercise-03-sqlalchemy-pandas/src/test_connection.py
```

The script:

- Establishes a SQLAlchemy connection.
- Retrieves the PostgreSQL server version.
- Counts records in `northwind.tbl_northwind`.

### 2. Create and retrieve users

```bash
exercise-03-sqlalchemy-pandas/.venv/bin/python exercise-03-sqlalchemy-pandas/src/create_users.py
```

The script uses SQLAlchemy Core to define a users table, create it if necessary, insert three sample records if the table is empty, and retrieve the records.

The table is created in `docker_learning.users`, not the pre-existing `public.users` table.

### 3. Create the exercise customers table

```bash
exercise-03-sqlalchemy-pandas/.venv/bin/python exercise-03-sqlalchemy-pandas/src/setup_tables.py
```

This script executes `sql/01_create_customers.sql` through SQLAlchemy.

It creates `docker_learning.customers` from distinct customer records in the source dataset.

### 4. Run Pandas analysis

```bash
exercise-03-sqlalchemy-pandas/.venv/bin/python exercise-03-sqlalchemy-pandas/src/analyze_northwind.py
```

The application loads the source table into a Pandas DataFrame and performs five analyses.

### 5. Run independent SQL validation

The independent validation queries are stored in:

`sql/02_validate_analysis.sql`

They can be executed in pgAdmin 4's Query Tool while connected to the `training` database.

## Analytical methodology

| Analysis | Method |
|---|---|
| Orders per customer | Count distinct order IDs grouped by customer |
| Revenue per product | Sum of `unitprice × quantity`, grouped by product |
| Average discount per category | Mean of `discount`, grouped by category |
| Employees with more than 50 orders | Count distinct order IDs per employee, filter above 50 |
| Late shipments | Identify distinct orders where `shippeddate > requireddate` |

Distinct order IDs are used because the source table contains order-detail records: a single order can have multiple product rows.

Revenue follows the assignment's specified formula and does not subtract discounts.

## Results

The source dataset contains 1,000 records.

| Metric | Result |
|---|---:|
| Source records | 1,000 |
| Distinct customers | 85 |
| Distinct products | 77 |
| Distinct categories | 8 |
| Maximum orders handled by one customer | 13 |
| Employees with more than 50 orders | 4 |
| Late-shipped orders | 18 |

### Highest-revenue product

| Product ID | Product | Revenue |
|---:|---|---:|
| 38 | Côte de Blaye | 73,569.20 |

### Employees handling more than 50 orders

| Employee ID | Employee | Distinct orders |
|---:|---|---:|
| 4 | Margaret Peacock | 76 |
| 3 | Janet Leverling | 57 |
| 1 | Nancy Davolio | 54 |
| 8 | Laura Callahan | 54 |

### Independent validation

The analytical results were independently checked using PostgreSQL queries.

All five validation checks matched the Pandas results:

- Source dataset dimensions and distinct entities.
- Maximum distinct orders per customer.
- Highest-revenue product.
- Number of employees with more than 50 distinct orders.
- Number of distinct late-shipped orders.

## Engineering decisions

**Schema isolation:** Exercise-created objects are stored in the dedicated `docker_learning` schema. Existing Week 2 objects are preserved.

**Read-only source analysis:** `northwind.tbl_northwind` is used as the source for analysis. The exercise does not modify the source table.

**Distinct order counting:** Order IDs are counted distinctly to avoid inflating order counts when an order contains multiple products.

**Revenue calculation:** Revenue is calculated using the assignment's formula, `unitprice × quantity`, without discount adjustments.

**Shipment analysis:** Late shipments are identified by comparing shipped dates with required dates. Duplicate order-detail rows are reduced to one record per order.

**Credential management:** Database credentials are stored in a local `.env` file and excluded from version control.

**Repeatable setup:** SQL table creation is maintained in versioned SQL scripts and executed through Python.

## Documentation and screenshots

### Source data validation

![Source data validation](documentation/01_source_data_validation.png)

### SQLAlchemy connection

![SQLAlchemy connection](documentation/02_sqlalchemy_connection.png)

### SQLAlchemy users table

![SQLAlchemy users table](documentation/03_sqlalchemy_users_table.png)

### Pandas analysis

![Pandas analysis 1](documentation/04_pandas_analysis_1.png)

![Pandas analysis 2](documentation/04_pandas_analysis_2.png)

![Pandas analysis 3](documentation/04_pandas_analysis_3.png)

### Independent SQL validation

![SQL validation 1](documentation/05_sql_independent_validation_1.png)

![SQL validation 2](documentation/05_sql_independent_validation_2.png)

![SQL validation 3](documentation/05_sql_independent_validation_3.png)

![SQL validation 4](documentation/05_sql_independent_validation_4.png)

![SQL validation 5](documentation/05_sql_independent_validation_5.png)

## Learning outcomes

- Connecting Python applications to PostgreSQL using SQLAlchemy.
- Managing database configuration securely with environment variables.
- Defining and querying tables with SQLAlchemy Core.
- Loading relational data into Pandas.
- Performing grouped aggregations and business analysis.
- Applying distinct counting to order-level metrics.
- Validating Python analytical results independently with SQL.
- Isolating exercise objects to protect existing database projects.

---
