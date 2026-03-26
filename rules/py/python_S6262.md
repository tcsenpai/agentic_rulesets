# AWS region should not be set with a hardcoded String

**Key:** `python:S6262`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `aws`

## Introduction

This rule raises an issue when the region configuration of the AWS client is hardcoded.

## Resources

### Documentation

  - AWS docs : [Operational Excellence
  Pillar](https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/welcome.html)

  - Stackoverflow : [Environment variables in
  AWS](https://stackoverflow.com/questions/63538531/aws-lambda-how-to-get-environment-variables)

## How To Fix

The solution involves externalizing these configurations using environment variables.

#### Noncompliant code example

```

import boto3

s3 = boto3.client("s3", region_name = "us-east-1") # Noncompliant region_name is hardcoded

```

#### Compliant solution

```

import os
import boto3

region = os.environ.get("AWS_REGION", "us-east-1")
s3 = boto3.client("s3", region_name = region) # Compliant region_name is set through an environment variable

```

## Root Cause

Hard-coding configuration values directly into your function code is an anti-pattern. This practice couples your code tightly to specific
deployment environments and makes it brittle, difficult to manage, and prone to errors.
