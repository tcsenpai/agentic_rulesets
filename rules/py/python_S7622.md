# boto3 operations that support pagination should be performed using paginators or manual pagination handling

**Key:** `python:S7622`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `aws`

## Resources

### Documentation

  - [Boto3 Paginators Guide](https://boto3.amazonaws.com/v1/documentation/api/latest/guide/paginators.html)

  - [S3 list_objects_v2 API
  Reference](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/s3/client/list_objects_v2.html)

  - [DynamoDB Query Paginator
  Reference](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dynamodb/paginator/Query.html)

## How To Fix

Use `boto3’s` built-in paginators to automatically handle pagination and retrieve all results. Paginators provide a simple interface
that handles the complexity of checking for continuation tokens and making multiple API calls. Replace direct service calls with
`paginator.paginate()` calls and iterate through all pages.

#### Noncompliant code example

```

import boto3
s3 = boto3.client("s3")

def lambda_handler(event, context):
    keys = []
    response = s3.list_objects_v2(Bucket="my-bucket")  # Noncompliant
    for obj in response.get("Contents", []):
        keys.append(obj["Key"])
    return keys

```

#### Compliant solution

```

import boto3
s3 = boto3.client("s3")

def lambda_handler(event, context):
    keys = []
    paginator = s3.get_paginator("list_objects_v2")
    for page in paginator.paginate(Bucket="my-bucket"):
        for obj in page.get("Contents", []):
            keys.append(obj["Key"])
    return keys

```

## Introduction

This rule raises an issue when `boto3` operations that support pagination are called without using paginators or manual pagination
handling.

## Root Cause

Many AWS services use pagination to limit the number of items returned in a single API call. For example, S3’s `list_objects_v2()`
returns a maximum of **1000** objects per call, and DynamoDB’s `scan()` returns up to **1MB** of data per call.
When you call these operations through boto3 without proper pagination handling, you only receive the first page of results. This means your
application silently operates on incomplete data, which can lead to incorrect logic and missed operations on resources that exist beyond the first
page.

### What is the potential impact?

Operating on incomplete data can cause missing critical resources, incorrect business logic based on partial datasets, and security vulnerabilities
where policies or access changes are not applied to the full resource set. These issues are often silent and difficult to detect in testing
environments with smaller datasets.
