# Exercise 05 — Docker Compose End-to-End Data Pipeline

## Overview

This project implements an end-to-end, containerized data ingestion pipeline using Docker Compose, Python, Pandas, SQLAlchemy, and PostgreSQL.

The pipeline loads the Northwind order-detail dataset from a shared CSV source into an isolated PostgreSQL database. It includes database initialization, source schema validation, data type conversion, connection retry logic, transactional loading, and independent SQL-based data-quality checks.

## Objectives

- Build a multi-container data engineering workflow using Docker Compose.
- Isolate the PostgreSQL environment from other project exercises.
- Load the Northwind CSV dataset into PostgreSQL.
- Validate source columns and transform data types.
- Implement database readiness checks and connection retries.
- Verify ingestion results using independent SQL queries.

## Architecture

The project uses two Docker Compose services:

| Service | Responsibility |
|---|---|
| `db` | PostgreSQL 16 database |
| `app` | Python-based data ingestion application |

PostgreSQL is exposed on host port `5435`. The application connects through Docker's internal service hostname `db` on port `5432`.

A PostgreSQL health check and health-based `depends_on` condition ensure that ingestion starts only after the database is ready.

### Data Flow

1. The source CSV is mounted read-only into the application container.
2. Pandas reads the source dataset.
3. The application validates the expected CSV columns.
4. Source column names are mapped to the target database naming convention.
5. Date fields and Boolean values are converted to appropriate data types.
6. The application waits for PostgreSQL readiness, retrying failed connections.
7. Existing target records are replaced within a database transaction.
8. Pandas inserts records in batches of 250.
9. The application verifies the target record count and reports the result.

## Technology Stack

- Docker
- Docker Compose
- Python 3.13
- PostgreSQL 16
- Pandas
- NumPy
- SQLAlchemy
- psycopg2-binary
- SQL

## Project Structure

```text
exercise-05-docker-compose-pipeline/
├── documentation/
│   ├── 01_ingestion_validation.png
│   ├── 02_docker_containers.png
│   ├── 03_ingestion_logs.png
│   ├── 04_data_quality_validation_1.png
│   ├── 04_data_quality_validation_2.png
│   ├── 04_data_quality_validation_3.png
│   ├── 04_data_quality_validation_4.png
│   ├── 04_data_quality_validation_5.png
│   └── 04_data_quality_validation_6.png
├── sql/
│   ├── 01_create_tblnorthwind.sql
│   └── 02_validate_ingestion.sql
├── src/
│   └── app.py
├── .dockerignore
├── .env
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── README.md
└── requirements.txt
```

The source dataset is shared from:

`raw_data/northwind_utf8.csv`

This file must exist at the repository root. It is mounted read-only into the application container rather than duplicated inside the exercise directory.

## Database Design

The target table is `public.tblnorthwind`.

It contains 31 columns covering order, customer, employee, product, supplier, and category information.

Database constraints include:

- Composite primary key on `(order_id, product_id)`.
- All columns defined as `NOT NULL`.
- Positive order quantities.
- Discounts between 0 and 1.
- Non-negative freight values.
- Valid required-date and shipment-date relationships.

The database initialization script is mounted into PostgreSQL's initialization directory. It runs when the database volume is first initialized.

## Configuration

Create a local environment file from the supplied example:

```bash
cp exercise-05-docker-compose-pipeline/.env.example exercise-05-docker-compose-pipeline/.env
```

Configure the following variables in `.env`:

| Variable | Purpose | Example |
|---|---|---|
| `POSTGRES_USER` | Database username | `northwind_admin` |
| `POSTGRES_PASSWORD` | Database password | Set locally |
| `POSTGRES_DB` | Database name | `db_northwind` |
| `POSTGRES_PORT` | Host port | `5435` |

Never commit `.env` or expose database credentials. The root `.gitignore` excludes environment files while allowing `.env.example`.

## Running the Pipeline

Run the following command from the repository root:

```bash
docker compose -f exercise-05-docker-compose-pipeline/docker-compose.yml up --build -d
```

Inspect the running containers:

```bash
docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
```

Inspect the ingestion logs:

```bash
docker logs northwind-ingestion-ex5
```

Expected successful output:

```text
Database connection established.
Northwind data ingestion completed successfully.
Source records: 1000
Records loaded: 1000
Target table: public.tblnorthwind
```

The application container exits after a successful ingestion. The PostgreSQL container remains running.

The ingestion application performs a full refresh: it truncates the target table and reloads the source records within a transaction.

## Database Access

The Exercise 5 database can be accessed through pgAdmin or another PostgreSQL client.

| Setting | Value |
|---|---|
| Host | `localhost` |
| Port | `5435` |
| Database | `db_northwind` |
| Username | `northwind_admin` |
| Password | Value configured in `.env` |

## Data Validation

Run the SQL statements in:

`sql/02_validate_ingestion.sql`

The validation script checks:

1. Total records and distinct business entities.
2. Unique order/product combinations.
3. NULL values in five critical columns.
4. Numeric business rules.
5. Boolean source-field conversion.
6. Required-date and shipment-date relationships.
7. Representative records.

### Validation Results

| Metric | Result |
|---|---:|
| Total records loaded | 1,000 |
| Distinct orders | 378 |
| Distinct customers | 85 |
| Distinct products | 77 |
| Unique order/product pairs | 1,000 |
| NULL values in five critical columns | 0 |
| Numeric rule violations | 0 |
| Invalid required dates | 0 |
| Invalid shipment dates | 0 |
| Late shipments | 47 |

The `discontinued` Boolean field contains:

| Value | Records |
|---|---:|
| `false` | 889 |
| `true` | 111 |

The 47 late shipments are retained as valid business records. They represent shipments made after their required dates, not ingestion or schema errors.

## Engineering Practices

- Isolated database service and named Docker volume.
- Separate host port to avoid conflicts with other exercises.
- PostgreSQL health check and health-based service dependency.
- Read-only source data mount.
- Explicit CSV schema validation.
- Date and Boolean type conversion.
- Database connection retry logic.
- Transactional table refresh and batch insertion.
- Independent SQL-based validation.
- Environment-based configuration and secret exclusion.
- Pinned Python dependencies.
- Docker build-context exclusions through `.dockerignore`.

## Screenshots and Evidence

The `documentation/` directory contains nine screenshots demonstrating:

1. Successful ingestion and record counts.
2. Independent Docker container status and port allocation.
3. Application ingestion logs.
4. Six data-quality validation result screenshots.

## Cleanup

Stop and remove the Exercise 5 containers and network:

```bash
docker compose -f exercise-05-docker-compose-pipeline/docker-compose.yml down
```

This preserves the named database volume.

To remove the Exercise 5 database volume as well:

```bash
docker compose -f exercise-05-docker-compose-pipeline/docker-compose.yml down -v
```

**Warning:** The second command permanently deletes the Exercise 5 database data.

Neither command targets the containers or volumes belonging to Exercises 1 or 4.

## Conclusion

This exercise demonstrates a reproducible, isolated, end-to-end data ingestion workflow using Docker Compose and PostgreSQL.

The pipeline successfully loaded and independently validated all 1,000 Northwind records, with database constraints, application-level checks, and SQL-based quality verification.

## 
