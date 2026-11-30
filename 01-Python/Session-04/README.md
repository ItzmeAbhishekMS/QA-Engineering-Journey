# Session 04 – Conditional Statements & Decision Making

## Overview

This session introduces conditional statements and decision-making logic in Python. These concepts help build automated validation rules and determine whether test execution results satisfy predefined requirements.

## Topics Covered

- Understanding conditional statements.
- `if` statements.
- `else` statements.
- `elif` statements.
- Comparison operators.
- Logical operators:
  - `and`
  - `or`
  - `not`
- Nested conditional statements.
- Multiple-condition validation.
- Boolean flags and decision-making logic.

## Practical Exercise

### qa_test_execution_engine.py

Developed a QA Test Execution Engine that validates multiple performance testing parameters against predefined acceptance criteria.

### Validation Parameters

- HTTP response status code.
- Average response time.
- CPU utilization percentage.
- Error rate percentage.
- Testing environment.

### Features

- Captures performance metrics through user inputs.
- Validates each parameter against its respective threshold.
- Generates individual validation statuses.
- Uses Boolean flags to determine whether each condition is satisfied.
- Applies logical `and` operations to evaluate all validation criteria.
- Generates a final performance test execution status.

### Validation Criteria

| Parameter        | Acceptance Criteria |
| ---------------- | ------------------- |
| HTTP Status Code | 200                 |
| Response Time    | <= 2 seconds        |
| CPU Usage        | <= 80%              |
| Error Rate       | <= 2%               |
| Environment      | QA or STAGING       |

## Key Learnings

- Understood how conditional statements control program execution.
- Learned to implement multiple validation conditions.
- Practised using logical operators for combined validations.
- Understood how Boolean flags can simplify decision-making.
- Implemented individual and overall test execution status checks.

## QA Engineering Application

Conditional statements are fundamental to automated test scripts, assertion handling, pass/fail determination, performance threshold validation and environment-based test execution.

## Status

**Completed**
