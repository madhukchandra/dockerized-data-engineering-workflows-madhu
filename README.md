# Dockerized Data Engineering Workflows

A practical Data Engineering portfolio demonstrating database management, Python data generation, SQLAlchemy integration, Pandas analytics, PostgreSQL ingestion, and containerized data pipelines.

This repository contains five progressively structured exercises developed as part of a Data Engineering Bootcamp. Each exercise demonstrates a different aspect of building, running, and validating data workflows using Python, SQL, PostgreSQL, and Docker.

## Project Overview

The repository progresses from foundational database operations to a containerized, multi-service data ingestion pipeline.

| Exercise | Project | Key Focus |
|---|---|---|
| 01 | [PostgreSQL with Docker](exercise-01-postgresql-docker/README.md) | PostgreSQL container setup, database creation, CSV import, and SQL validation |
| 02 | [Python Random Data Generator](exercise-02-python-random-generator/README.md) | Synthetic data generation using Python, NumPy, and Pandas, with local and Docker execution |
| 03 | [SQLAlchemy and Pandas](exercise-03-sqlalchemy-pandas/README.md) | Python-to-PostgreSQL connectivity, SQLAlchemy, database table creation, and Pandas analysis |
| 04 | [Dockerized PostgreSQL Data Ingestion](exercise-04-docker-postgresql-ingestion/README.md) | Containerized ingestion, database constraints, and data-quality validation |
| 05 | [Docker Compose Data Pipeline](exercise-05-docker-compose-pipeline/README.md) | Multi-container orchestration, PostgreSQL health checks, automated ingestion, and pipeline validation |



## Project Scope

This repository focuses on practical Data Engineering foundations, particularly relational databases, Python-based data processing, containerization, and ingestion pipeline development.

The five exercises represent a progression from individual tools and components to an integrated, multi-container data pipeline.

---

**Project:** Dockerized Data Engineering Workflows  
**Domain:** Data Engineering  
**Focus:** Python | SQL | PostgreSQL | Docker | Docker Compose | Data Ingestion | Data Quality


## Technologies and Tools

The portfolio uses the following technologies:

- **Python 3.13** – Data generation, ingestion, and application logic.
- **PostgreSQL 16** – Relational database management and structured data storage.
- **Docker** – Containerization of Python applications and PostgreSQL services.
- **Docker Compose** – Multi-container application orchestration.
- **SQL** – Database creation, table definitions, constraints, and data validation.
- **SQLAlchemy** – Python database connectivity and SQL execution.
- **Pandas** – Data manipulation, transformation, and analytical queries.
- **NumPy** – Synthetic data generation and numerical operations.
- **psycopg2** – PostgreSQL connectivity from Python.
- **python-dotenv** – Environment-based application configuration.
- **Git and GitHub** – Version control and project documentation.

## Repository Structure

```text
dockerized-data-engineering-workflows/
│
├── exercise-01-postgresql-docker/
│   ├── documentation/
│   ├── sql/
│   └── README.md
│
├── exercise-02-python-random-generator/
│   ├── documentation/
│   ├── random_generator.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── README.md
│
├── exercise-03-sqlalchemy-pandas/
│   ├── documentation/
│   ├── sql/
│   ├── src/
│   ├── requirements.txt
│   └── README.md
│
├── exercise-04-docker-postgresql-ingestion/
│   ├── documentation/
│   ├── sql/
│   ├── src/
│   ├── requirements.txt
│   └── README.md
│
├── exercise-05-docker-compose-pipeline/
│   ├── documentation/
│   ├── sql/
│   ├── src/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── requirements.txt
│   └── README.md
│
├── raw_data/
│   └── northwind_utf8.csv
│
├── .gitignore
└── README.md
```

Each exercise has its own README containing detailed implementation notes, execution instructions, SQL scripts, and supporting documentation where applicable.

## Shared Dataset

The repository includes a shared Northwind dataset:

`raw_data/northwind_utf8.csv`

This dataset is used by the relevant database ingestion and data processing exercises. Keeping the source data in a common root-level directory avoids unnecessary duplication and provides a consistent input for the workflows.

## Prerequisites

To reproduce the exercises, the following tools and software are recommended:

- Python 3.13
- Docker Desktop
- Docker Compose (included with modern Docker Desktop installations)
- Git
- A PostgreSQL-compatible SQL client, such as `psql`
- A code editor such as Visual Studio Code

Individual exercises may require additional setup or configuration. Refer to the relevant exercise README before running its workflow.

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd dockerized-data-engineering-workflows
```

### 2. Explore the exercises

Each exercise is independently documented. Start with Exercise 01 and progress through Exercise 05 to follow the development of increasingly integrated data workflows.

### 3. Configure environment variables

Where an exercise requires database credentials or connection settings, copy its example environment file:

```bash
cp exercise-01-postgresql-docker/.env.example exercise-01-postgresql-docker/.env
```

Repeat this for the other exercises that provide an `.env.example` file.

Update the local `.env` values to match your environment. Never commit actual credentials or passwords.

### 4. Follow the individual exercise instructions

Use the execution, configuration, and validation instructions in each exercise's README.

The exercises are documented separately so that their dependencies and database configurations can be understood and reproduced independently.

## Data Quality and Validation

Data quality and verification are important throughout this portfolio.

Depending on the exercise, validation includes:

- Database and table existence checks.
- Record counts and data dimension checks.
- SQL query validation.
- Python database connection verification.
- Data integrity and constraint checks.
- NULL and numeric-value validation.
- Date consistency checks.
- Container health and application execution checks.
- End-to-end ingestion verification.

Screenshots supporting the implementation and validation results are available in the respective `documentation/` directories.

## Configuration and Security

Environment files containing local credentials are excluded from version control through `.gitignore`.

The repository provides `.env.example` templates where configuration is required. These templates document the expected environment variables without publishing local credentials.

Python virtual environments, bytecode caches, and operating-system-generated files are also excluded from version control.

## Learning Outcomes

Through these five exercises, the portfolio demonstrates practical experience with:

1. Setting up and managing PostgreSQL databases in Docker containers.
2. Generating and handling structured data with Python.
3. Connecting Python applications to relational databases using SQLAlchemy.
4. Performing data transformations and analysis with Pandas.
5. Building automated PostgreSQL ingestion workflows.
6. Applying database constraints and validating data integrity.
7. Containerizing applications and managing dependencies.
8. Orchestrating multi-container services with Docker Compose.
9. Configuring services through environment variables.
10. Documenting and validating reproducible data engineering workflows.

##
