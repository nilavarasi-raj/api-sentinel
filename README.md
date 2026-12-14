# API Sentinel

> Automated API Validation for Reliable Services.

## Project Overview

API Sentinel is an industry-inspired REST API test automation
project built using Python, Requests, and Pytest.

The project focuses on functional testing, negative testing,
response validation, data consistency, header validation,
and expected failure handling.

## Technology Stack

- Python 3.13.0
- Requests
- Pytest
- Pytest HTML
- JSONPlaceholder REST API
- Visual Studio Code
- Git & GitHub

## Current Test Coverage

| Test Case ID | Test Scenario | Status |
|---|---|---|
| API_GET_001 | Retrieve a single post | Passed |
| API_GET_002 | Retrieve all posts | Passed |
| API_GET_003 | Retrieve a nonexistent post | Passed |
| API_GET_004 | Validate response fields | Passed |
| API_GET_005 | Validate response data types | Passed |
| API_GET_006 | Validate Content-Type | Passed |
| API_POST_001 | Create a post | Passed |
| API_POST_002 | Request vs response validation | Passed |
| API_POST_003 | Generated resource ID validation | Passed |
| API_POST_004 | Response data type validation | Passed |
| API_POST_005 | Request and response Content-Type validation | Passed |
| API_PUT_001 | Update an existing post | Passed |
| API_PUT_002 | Validate updated response values | Passed |
| API_PUT_003 | Resource ID consistency validation | Passed |
| API_PUT_004 | Update a nonexistent resource | Passed |
| API_PUT_005 | Response data type validation | Passed |
| API_PUT_006 | Request and response Content-Type validation | Passed |
| API_PATCH_001 | Partial resource update | Passed |
| API_PATCH_002 | Validate updated field value | Passed |
| API_PATCH_003 | Validate unchanged fields | Passed |
| API_PATCH_004 | Update a nonexistent resource | XFAIL |
| API_DELETE_001 | Delete an existing resource | Passed |

## Latest Regression Results

Execution Date: 14 December 2026

| Metric | Result |
|---|---|
| Total Test Cases | 22 |
| Passed | 21 |
| Expected Failures (XFAIL) | 1 |
| Unexpected Failures | 0 |
| Execution Time | 23.84 seconds |

## Known API Limitation

The JSONPlaceholder demo API returned HTTP 200 instead
of the expected HTTP 404 when a PATCH request was sent
for a nonexistent resource.

This observed behaviour is documented using Pytest's
XFAIL marker without changing the expected assertion
simply to make the test pass.

## Testing Concepts Covered

- REST API functional testing
- Positive and negative testing
- HTTP status code validation
- Request payload validation
- Response body validation
- Response data type validation
- Request and response header validation
- Dynamic endpoint construction
- Resource ID consistency validation
- Unchanged field validation
- Multi-request data comparison
- Expected failure handling using Pytest XFAIL
- Regression testing

## Project Structure

    api-sentinel/
    ├── tests/
    │   ├── test_get_api.py
    │   ├── test_post_api.py
    │   ├── test_put_api.py
    │   ├── test_patch_api.py
    │   └── test_delete_api.py
    ├── .gitignore
    ├── requirements.txt
    └── README.md

## Installation

    python -m venv .venv

    .\.venv\Scripts\Activate.ps1

    python -m pip install -r requirements.txt

## Test Execution

Run all test cases:

    python -m pytest tests/ -v

Run tests with expected failure details:

    python -m pytest tests/ -v -rx

Run individual API tests:

    python -m pytest tests/test_get_api.py -v -s

    python -m pytest tests/test_post_api.py -v -s

    python -m pytest tests/test_put_api.py -v -s

    python -m pytest tests/test_patch_api.py -v -s

    python -m pytest tests/test_delete_api.py -v -s

## Application Under Test

https://jsonplaceholder.typicode.com/

JSONPlaceholder is a public demo REST API.
Create, update, and delete operations are simulated
and do not permanently modify server-side resources.

## Project Roadmap

- [x] Phase 1 - Project setup
- [x] Phase 2 - GET API testing
- [x] Phase 3 - POST API testing
- [x] Phase 4 - PUT API testing
- [x] Phase 5 - PATCH API testing
- [ ] Phase 6 - DELETE API testing (1 of 3 completed)
- [ ] Phase 7 - Authentication testing
- [ ] Phase 8 - JSON schema validation
- [ ] Phase 9 - Reusable framework and fixtures
- [ ] Phase 10 - HTML and Allure reporting
- [ ] Phase 11 - CI/CD integration

## Project Status

In Progress - Phase 6.

## Author

Nilavarasi Raj