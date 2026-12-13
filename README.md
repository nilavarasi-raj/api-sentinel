# API Sentinel

Automated API Validation for Reliable Services.

## Project Overview

API Sentinel is a Python and Pytest-based REST API
test automation project designed to validate API
functionality, response data, headers, and error handling.

## Technology Stack

- Python
- Requests
- Pytest
- Pytest HTML
- JSONPlaceholder REST API
- Visual Studio Code

## Current Test Coverage

| Test ID | Test Scenario | Status |
|---|---|---|
| API_GET_001 | Retrieve a single post | Passed |
| API_GET_002 | Retrieve all posts | Passed |
| API_GET_003 | Retrieve a nonexistent post | Passed |
| API_GET_004 | Validate response fields | Passed |
| API_GET_005 | Validate response data types | Passed |
| API_GET_006 | Validate Content-Type header | Passed |

## Test Execution Results

- Total Test Cases: 6
- Passed: 6
- Failed: 0
- Pass Rate: 100%
- Latest Recorded Execution Time: 7.00 seconds

## Project Structure

    api-sentinel/
    ├── tests/
    │   └── test_get_api.py
    ├── .gitignore
    ├── requirements.txt
    └── README.md

## Installation

    python -m venv .venv

    .\.venv\Scripts\Activate.ps1

    python -m pip install -r requirements.txt

## Test Execution

    python -m pytest tests/ -v -s

## Application Under Test

https://jsonplaceholder.typicode.com/

This project uses a public demo REST API for learning
and test automation practice.

## Project Roadmap

- [x] Project setup
- [x] GET API testing
- [ ] POST API testing
- [ ] PUT API testing
- [ ] PATCH API testing
- [ ] DELETE API testing
- [ ] Authentication testing
- [ ] JSON schema validation
- [ ] Reusable API framework
- [ ] HTML test reporting
- [ ] CI/CD integration

## Project Status

In Progress - Phase 2 completed.

## Author

Nilavarasi Raj