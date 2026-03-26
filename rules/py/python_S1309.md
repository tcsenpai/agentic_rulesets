# Track uses of noqa comments

**Key:** `python:S1309`
**Type:** CODE_SMELL
**Severity:** INFO
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: INFO

## Root Cause

This rule allows you to track the usage of `noqa` comments used to suppress specific linting issues.

### Noncompliant code example

```

... # noqa: S100

```
