# Track uses of "NOSONAR" comments

**Key:** `python:NoSonar`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `bad-practice`

## Root Cause

Any issue to quality rule can be deactivated with the `NOSONAR` marker. This marker is pretty useful to exclude false-positive results
but it can also be used abusively to hide real quality flaws.

This rule raises an issue when `NOSONAR` is used.

### Noncompliant code example

```

for d in lib_dirs:
    # NOSONAR: lib_dirs is undefined
    pass

```
