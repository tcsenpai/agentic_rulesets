# Statements should be on separate lines

**Key:** `python:OneStatementPerLine`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** FORMATTED (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `convention`

## Root Cause

Putting multiple statements on a single line lowers the code readability and makes debugging the code more complex.

```

if (True): print("hello") # Noncompliant

```

Write one statement per line to improve readability.

```

if (True):
    print("hello")

```
