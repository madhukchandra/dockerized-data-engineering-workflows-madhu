# Exercise 01 — PostgreSQL with Docker

## Overview

This exercise demonstrates how to deploy PostgreSQL using Docker, create a database and table, import CSV data, and validate the ingested records using SQL.

The exercise uses a five-record sample extracted from the Northwind dataset. The original source dataset is preserved separately in the repository-level `raw_data/` directory.

## Technology Stack

- Docker
- PostgreSQL 16
- psql
- SQL
- CSV

## Project Structure

```text
dockerized-data-engineering-workflows/
├── .gitignore
├── raw_data/
│   └── northwind_utf8.csv
└── exercise-01-postgresql-docker/
    ├── .env.example
    ├── data/
    │   └── northwind_sample.csv
    ├── documentation/
    │   ├── 01_postgresql_docker_import.png
    │   └── 02_postgresql_table_schema.png
    ├── sql/
    │   ├── 01_create_tblnorthwind.sql
    │   ├── 02_validate_tblnorthwind.sql
    │   └── 03_import_northwind_sample.sql
    └── README.md
```

The complete Northwind source dataset is maintained in the repository-level `raw_data/` directory. The exercise-specific sample contains five records.

## Implementation

All commands below are intended to be executed from the repository root unless stated otherwise.

### 1. Pull the PostgreSQL image

```bash
docker pull postgres:16
```

### 2. Configure environment variables

The PostgreSQL credentials are managed through environment variables.

The repository includes an `.env.example` template containing placeholder values. For a fresh setup, create the local environment file:

```bash
cp exercise-01-postgresql-docker/.env.example exercise-01-postgresql-docker/.env
```

Update `POSTGRES_PASSWORD` in the local `.env` file with your own password.

The actual `.env` file is excluded from version control through the repository-level `.gitignore`. Only `.env.example`, containing placeholder credentials, is intended for publication.

### 3. Start the PostgreSQL container

For the initial setup, create and start the container:

```bash
docker run --name northwind-postgres-ex1 --env-file exercise-01-postgresql-docker/.env -p 5433:5432 -v northwind_ex1_data:/var/lib/postgresql/data -d postgres:16
```

The container uses:
- Host port `5433`, mapped to container port `5432`.
- Named volume `northwind_ex1_data` for persistent database storage.
- Environment variables for PostgreSQL initialization.

If the container already exists and has been stopped, restart it instead:

```bash
docker start northwind-postgres-ex1
```

### 4. Create the database

Connect to the PostgreSQL maintenance database:

```bash
docker exec -it northwind-postgres-ex1 psql -U northwind_admin -d postgres
```

Create the exercise database:

```sql
CREATE DATABASE db_northwind;
```

Connect to the newly created database:

```sql
\c db_northwind
```

### 5. Create the source table

Execute the table-definition script from the repository root:

```bash
docker exec -i northwind-postgres-ex1 psql -U northwind_admin -d db_northwind < exercise-01-postgresql-docker/sql/01_create_tblnorthwind.sql
```

The table `public.tblnorthwind` contains 31 columns with explicitly defined PostgreSQL data types.

### 6. Transfer and import the sample CSV

Copy the sample CSV file from the host into the running PostgreSQL container:

```bash
docker cp exercise-01-postgresql-docker/data/northwind_sample.csv northwind-postgres-ex1:/tmp/northwind_sample.csv
```

Execute the dedicated import script:

```bash
docker exec -i northwind-postgres-ex1 psql -U northwind_admin -d db_northwind < exercise-01-postgresql-docker/sql/03_import_northwind_sample.sql
```

The import script uses PostgreSQL's `\copy` command with an explicit mapping of all 31 source columns to their corresponding target columns.

Expected result:

```text
COPY 5
```

**Note:** The CSV is transferred into the container first because `\copy` reads the file from the filesystem accessible to the `psql` client. In this exercise, the client runs inside the PostgreSQL container.

### 7. Validate the imported data

Execute the validation script:

```bash
docker exec -i northwind-postgres-ex1 psql -U northwind_admin -d db_northwind < exercise-01-postgresql-docker/sql/02_validate_tblnorthwind.sql
```

The script checks:

- Total record count and distinct identifiers.
- Duplicate order identifiers.
- Missing values in critical fields.
- Invalid quantities, prices, discounts, and freight.
- Date consistency.
- Imported record inspection.

## Validation Results

| Validation | Result |
|---|---:|
| Records imported | 5 |
| Distinct orders | 5 |
| Duplicate order IDs | 0 |
| Distinct customers | 5 |
| Distinct products | 3 |
| Missing critical values | 0 |
| Invalid quantities | 0 |
| Invalid unit prices | 0 |
| Invalid discounts | 0 |
| Invalid freight | 0 |
| Invalid date relationships | 0 |

All five sample records passed the implemented validation checks.

## Screenshots

### PostgreSQL Data Import

![PostgreSQL Docker Import](documentation/01_postgresql_docker_import.png)

### PostgreSQL Table Schema

![PostgreSQL Table Schema](documentation/02_postgresql_table_schema.png)

## Key Engineering Decisions

1. **Container isolation:** PostgreSQL runs in a dedicated Docker container, separate from the host database.
2. **Port separation:** Host port `5433` prevents conflicts with the existing local PostgreSQL service.
3. **Persistent storage:** A named Docker volume retains database files independently of the container lifecycle.
4. **Credential management:** Environment variables are used for initialization, while actual credentials remain outside version control.
5. **Explicit schema definition:** PostgreSQL data types are defined before ingestion instead of relying on implicit type inference.
6. **Controlled ingestion:** A five-record sample is used for the initial import, preserving the original source dataset.
7. **Data validation:** SQL checks verify completeness, uniqueness, numeric validity, and date consistency.

## Cleanup

To stop the container:

```bash
docker stop northwind-postgres-ex1
```

To restart it later:

```bash
docker start northwind-postgres-ex1
```

To remove the container while retaining its persistent data:

```bash
docker rm -f northwind-postgres-ex1
```

**Warning:** Removing the named volume permanently deletes the database data. Do not remove `northwind_ex1_data` unless the data is intentionally disposable.

## Learning Outcomes

- Running PostgreSQL using an official Docker image.
- Configuring containers with environment variables.
- Mapping host and container ports.
- Persisting database files using Docker volumes.
- Creating databases and tables using `psql`.
- Transferring files into containers using `docker cp`.
- Loading CSV data into PostgreSQL.
- Validating ingested data using SQL.
