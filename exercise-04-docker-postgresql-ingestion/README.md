# Exercise 4: Dockerized PostgreSQL Data Ingestion with Python

## Overview

This exercise implements a repeatable data ingestion pipeline that loads the Northwind dataset from a CSV file into a PostgreSQL database running inside Docker.

Python, Pandas, and SQLAlchemy are used to read, transform, and load the source data. The target PostgreSQL table is created with explicit data types, a composite primary key, `NOT NULL` requirements, and `CHECK` constraints to enforce data quality.

The pipeline loads 1,000 records across 31 columns and supports repeatable execution without accumulating duplicate records.

## Objectives

- Run an isolated PostgreSQL database using Docker.
- Create a structured PostgreSQL table for the Northwind dataset.
- Read and profile a CSV source file using Pandas.
- Map source column names to a consistent SQL naming convention.
- Convert date and Boolean fields to appropriate database types.
- Load records into PostgreSQL using SQLAlchemy.
- Validate record counts, uniqueness, null values, and business rules.
- Implement a repeatable transactional reload process.

## Technologies

- Python 3.13
- PostgreSQL 16
- Docker
- Pandas 3.1.2
- SQLAlchemy 2.0.48
- psycopg2-binary 2.9.11
- python-dotenv 1.2.4

## Project Structure

```text
exercise-04-docker-postgresql-ingestion/
├── documentation/
│   ├── 01_ingestion_validation.png
│   ├── 02_postgresql_table_schema.png
│   └── 03_python_data_ingestion.png
├── sql/
│   ├── 01_create_tblnorthwind.sql
│   └── 02_validate_ingestion.sql
├── src/
│   └── load_northwind.py
├── .env.example
├── requirements.txt
└── README.md
```

The actual `.env` file and `.venv/` directory are intentionally excluded from version control.

## Source Data

The source file is shared at the repository level:

`raw_data/northwind_utf8.csv`

Dataset profile:

| Attribute | Result |
|---|---:|
| Source records | 1,000 |
| Source columns | 31 |
| Distinct orders | 378 |
| Distinct customers | 85 |
| Distinct products | 77 |
| Unique order-product combinations | 1,000 |
| Missing values | 0 |
| Fully duplicated rows | 0 |

The CSV contains duplicate source column names. Pandas identifies the second occurrence of `unitPrice` as `unitPrice.1`. The ingestion script explicitly maps all 31 source columns to distinct PostgreSQL column names.

## Database Configuration

The PostgreSQL database runs in a dedicated Docker container:

| Setting | Value |
|---|---|
| Container | `northwind-postgres-ex4` |
| Image | `postgres:16` |
| Database | `northwind_ingestion` |
| Host | `localhost` |
| Host port | `5434` |
| Container port | `5432` |
| Database user | `ingestion_admin` |
| Persistent volume | `northwind_ex4_data` |

The container uses a named Docker volume to preserve database data.

### Environment Variables

Create a local `.env` file using `.env.example` as a template.

Example configuration:

```env
POSTGRES_USER=ingestion_admin
POSTGRES_PASSWORD=replace_with_your_own_password
POSTGRES_DB=northwind_ingestion
POSTGRES_PORT=5434
POSTGRES_HOST=localhost
```

Use your own local password. Never commit `.env` or expose database credentials.

## Setup and Execution

### 1. Start the PostgreSQL container

If the container has already been created, start it with:

```bash
docker start northwind-postgres-ex4
```

For a fresh setup, create the container using:

```bash
docker run --name northwind-postgres-ex4 \
  --env-file exercise-04-docker-postgresql-ingestion/.env \
  -p 5434:5432 \
  -v northwind_ex4_data:/var/lib/postgresql/data \
  -d postgres:16
```

Wait until PostgreSQL is ready:

```bash
docker logs northwind-postgres-ex4
```

### 2. Create the database table

Execute the SQL schema:

```bash
docker exec -i northwind-postgres-ex4 \
psql -U ingestion_admin -d northwind_ingestion \
< exercise-04-docker-postgresql-ingestion/sql/01_create_tblnorthwind.sql
```

The table `public.tblnorthwind` contains 31 columns.

Its primary key is the composite key:

```sql
PRIMARY KEY (order_id, product_id)
```

Additional constraints enforce valid quantities, discounts, freight, and dates.

### 3. Create and activate the Python environment

From the repository root:

```bash
python3 -m venv exercise-04-docker-postgresql-ingestion/.venv
```

Install dependencies:

```bash
exercise-04-docker-postgresql-ingestion/.venv/bin/python -m pip install -r exercise-04-docker-postgresql-ingestion/requirements.txt
```

### 4. Run the ingestion pipeline

```bash
exercise-04-docker-postgresql-ingestion/.venv/bin/python exercise-04-docker-postgresql-ingestion/src/load_northwind.py
```

Expected output:

```text
Northwind data ingestion completed successfully.
Source records: 1000
Records loaded: 1000
Target table: public.tblnorthwind
```

### 5. Validate the ingested data

```bash
docker exec -i northwind-postgres-ex4 \
psql -U ingestion_admin -d northwind_ingestion \
< exercise-04-docker-postgresql-ingestion/sql/02_validate_ingestion.sql
```

The validation script checks:

- Total records and distinct business entities.
- Unique order-product combinations.
- NULL values in critical columns.
- Numeric business rules.
- Boolean conversion.
- Shipment date consistency.
- Representative loaded records.

## Data Ingestion Results

The pipeline successfully loaded all 1,000 source records into PostgreSQL.

| Validation metric | Result |
|---|---:|
| Total records loaded | 1,000 |
| Distinct orders | 378 |
| Distinct customers | 85 |
| Distinct products | 77 |
| Unique order-product pairs | 1,000 |
| Critical NULL values | 0 |
| Invalid quantities | 0 |
| Negative unit prices | 0 |
| Invalid discounts | 0 |
| Negative freight values | 0 |
| Invalid shipment dates | 0 |

### Shipment Analysis

| Metric | Result |
|---|---:|
| Late-shipped product records | 47 |
| Distinct late-shipped orders | 18 |

Late-shipped records count individual product line items, while distinct late-shipped orders count each affected order once.

### Boolean Conversion

The source CSV stores `discontinued` as integer values `0` and `1`. The Python pipeline converts these values into PostgreSQL Boolean values.

| Boolean value | Records |
|---|---:|
| False | 889 |
| True | 111 |

## Repeatability and Transaction Management

The ingestion process uses a database transaction to execute the following operations:

1. Truncate the existing target table.
2. Insert the complete source dataset in batches of 250 records.
3. Query the target record count.
4. Commit the transaction after successful execution.

If an error occurs during the transaction, PostgreSQL rolls back the changes.

The pipeline was executed repeatedly. Each successful execution retained exactly 1,000 records and 1,000 unique order-product combinations.

This provides a repeatable full-refresh ingestion pattern for the exercise.

## Technical Decisions

- **Dedicated Docker database:** Isolates this exercise from the existing local PostgreSQL training database and other exercises.
- **Explicit column mapping:** Prevents ambiguous or duplicate source column names from causing incorrect column alignment.
- **Typed PostgreSQL schema:** Uses appropriate integer, date, numeric, text, and Boolean types.
- **Composite primary key:** Uses `(order_id, product_id)` to identify individual order line items.
- **Data integrity constraints:** Enforces non-null values and basic business rules at database level.
- **Batch insertion:** Uses Pandas `to_sql()` with SQLAlchemy and batches of 250 records.
- **Transactional reload:** Prevents partial data replacement and makes repeated runs predictable.
- **Persistent storage:** Uses a named Docker volume to retain database data.

## Documentation and Evidence

### 1. Ingestion Validation

![Ingestion validation](documentation/01_ingestion_validation.png)

### 2. PostgreSQL Table Schema

![PostgreSQL table schema](documentation/02_postgresql_table_schema.png)

### 3. Python Data Ingestion

![Python data ingestion](documentation/03_python_data_ingestion.png)

## Learning Outcomes

- Containerized PostgreSQL database deployment.
- Python-based relational database ingestion.
- Pandas data preparation and schema mapping.
- SQLAlchemy database connectivity and transaction management.
- PostgreSQL primary keys and data integrity constraints.
- Batch insertion and repeatable full-refresh loading.
- Independent SQL-based data validation.

---
