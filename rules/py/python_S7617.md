# Reserved environment variable names should not be overridden in Lambda functions

**Key:** `python:S7617`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: MEDIUM
- **MAINTAINABILITY**: HIGH

**Tags:** `aws`

## How To Fix

Avoid modifying any environment variable names that are reserved by AWS Lambda. Use custom environment variable names that do not conflict with AWS
Lambda’s reserved names. Always prefix your custom environment variables with a unique identifier or use descriptive names that clearly indicate they
are application-specific.

#### Noncompliant code example

```

import os

def lambda_handler(event, context):
  os.environ['AWS_REGION'] = "us-west-2"  # Noncompliant: overriding AWS Lambda reserved environment variable
  return {"statusCode": 200}

```

#### Compliant solution

```

import os

def lambda_handler(event, context):
  os.environ['APP_REGION'] = "us-west-2" # Compliant: using custom environment variable names
  return {"statusCode": 200}

```

## Resources

### Documentation

  - AWS documentation - [AWS Lambda environment variables
  documentation](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html)

  - AWS documentation - [AWS Lambda Python handler documentation](https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html)

### Standards

CWE-20: Improper Input Validation

## Introduction

Reserved environment variable names should not be overridden in Lambda functions

## Root Cause

AWS Lambda reserves certain environment variable names for its internal operations and runtime management. These reserved variables, such as
'_HANDLER', '_X_AMZN_TRACE_ID', 'AWS_REGION', and others, are automatically set by the Lambda service and contain critical information about the
function’s execution context. When application code overrides these reserved environment variables by assigning new values to them, it can disrupt the
Lambda runtime’s ability to function correctly. The Lambda service relies on these variables to manage function execution, implement tracing, handle
authentication, and maintain proper communication with other AWS services.

### What is the potential impact?

Overriding reserved environment variables can lead to unpredictable Lambda function behavior, runtime failures, broken tracing and monitoring
capabilities, authentication issues with AWS services, and difficulty in debugging production problems. This can result in service outages and
degraded system reliability.
