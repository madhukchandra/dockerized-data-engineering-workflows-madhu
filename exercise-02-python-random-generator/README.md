# Exercise 02 — Random Integer Generator with Python and Docker

## Overview

This exercise demonstrates how to build and containerize a Python command-line application that generates random integers within a user-defined range.

The application accepts three command-line arguments, generates random integers, and displays the results in a Pandas DataFrame.

It is designed to run both locally and inside a Docker container.

## Technology Stack

- Python 3.13
- Pandas
- argparse
- Docker
- Dockerfile

## Project Structure

```text
exercise-02-python-random-generator/
├── documentation/
│   ├── 01_local_python_execution.png
│   ├── 02_docker_container_execution.png
│   └── 03_docker_input_validation.png
├── .dockerignore
├── Dockerfile
├── random_generator.py
├── requirements.txt
└── README.md
```

The local `.venv/` directory is excluded from Docker build contexts and version control.

## Application Features

The application accepts three required command-line arguments:

| Argument | Description |
|---|---|
| `--count` | Number of random integers to generate |
| `--min` | Minimum permitted integer |
| `--max` | Maximum permitted integer |

Additional input validation ensures:

- The requested count must be greater than zero.
- The minimum value cannot exceed the maximum value.
- Both range boundaries are inclusive.

## Implementation

### 1. Set up the Python environment

Create an isolated virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

### 2. Run the application locally

From the exercise directory:

```bash
python random_generator.py --count 10 --min 1 --max 100
```

The application generates ten random integers between 1 and 100 and displays them in a Pandas DataFrame.

### 3. Validate input handling

Test an invalid count:

```bash
python random_generator.py --count 0 --min 1 --max 100
```

Expected error:

```text
error: --count must be greater than zero.
```

Test an invalid range:

```bash
python random_generator.py --count 10 --min 100 --max 1
```

Expected error:

```text
error: --min cannot be greater than --max.
```

### 4. Build the Docker image

From the repository root:

```bash
docker build -t random-integer-generator:1.0 ./exercise-02-python-random-generator
```

### 5. Run the application inside Docker

```bash
docker run --rm random-integer-generator:1.0 --count 10 --min 1 --max 100
```

The container generates and displays the requested integers without requiring Python or Pandas to be installed on the host.

### 6. Validate error handling inside Docker

Test an invalid count:

```bash
docker run --rm random-integer-generator:1.0 --count 0 --min 1 --max 100
```

Test an invalid range:

```bash
docker run --rm random-integer-generator:1.0 --count 10 --min 100 --max 1
```

Both inputs are rejected with the expected error messages.

## Screenshots

### 1. Local Python Execution

![Local Python execution](documentation/01_local_python_execution.png)

### 2. Docker Container Execution

![Docker container execution](documentation/02_docker_container_execution.png)

### 3. Docker Input Validation

![Docker input validation](documentation/03_docker_input_validation.png)

## Docker Engineering Decisions

1. **Lightweight base image:** `python:3.13-slim` provides a smaller Python runtime.
2. **Pinned dependencies:** Exact package versions in `requirements.txt` improve build reproducibility.
3. **Layer optimization:** Dependencies are installed before application code to improve Docker build caching.
4. **Build context optimization:** `.dockerignore` excludes the local virtual environment and unnecessary files.
5. **Command-line execution:** Docker's `ENTRYPOINT` allows arguments to be passed directly to the application.
6. **Automatic container cleanup:** The `--rm` option removes the container after execution.

## Validation Results

| Test | Result |
|---|---|
| Local application execution | Passed |
| Requested number of integers | Passed |
| Integer range validation | Passed |
| Invalid count rejection | Passed |
| Invalid range rejection | Passed |
| Docker image build | Passed |
| Docker container execution | Passed |
| Docker error handling | Passed |
| Docker build context exclusion | Passed |

## Learning Outcomes

- Building Python command-line applications with `argparse`.
- Generating random integers using Python.
- Displaying generated data using Pandas.
- Managing isolated Python environments.
- Pinning Python dependencies.
- Building Docker images using Dockerfiles.
- Optimizing Docker build contexts using `.dockerignore`.
- Passing command-line arguments to Docker containers.
- Validating application behaviour inside containers.