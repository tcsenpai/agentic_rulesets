# Constructor attributes of date and time objects should be in the range of possible values

**Key:** `python:S6882`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: MEDIUM
- **MAINTAINABILITY**: HIGH
- **SECURITY**: LOW

**Tags:** `datetime`

## How To Fix

Set attribute values with values that are within the range of possible values.

#### Noncompliant code example

```

def foo():
    dt = datetime(year=2024, day=66, month=1, hour=16, minute=1) # ValueError: day is out of range for month

```

#### Compliant solution

```

def foo():
    dt = datetime(year=2024, day=1, month=1, hour=16, minute=1)

```

## Resources

### Documentation

  - Python documentation - [datetime](https://docs.python.org/3/library/datetime.html#)

## Introduction

This rule raises an issue when an incorrect value is set as an attribute of `datetime.date`, `datetime.time`, or
`datetime.datetime`

## Root Cause

Setting a date attribute value with a value which is out of the range of possible values will lead to a `ValueError`.
