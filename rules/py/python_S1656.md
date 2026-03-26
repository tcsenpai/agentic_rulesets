# Variables should not be self-assigned

**Key:** `python:S1656`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `confusing`, `convention`

## Root Cause

There is no reason to re-assign a variable to itself. Either this statement is redundant and should be removed, or the re-assignment is a mistake
and some other value or variable was intended for the assignment instead.

### Noncompliant code example

```

name = name

```

### Compliant solution

```

name = other.name

```
