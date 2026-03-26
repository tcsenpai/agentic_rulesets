# The "print" statement should not be used

**Key:** `python:PrintStatementUsage`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `obsolete`, `python3`

## Root Cause

The `print` statement was removed in Python 3.0. The built-in function should be used instead.

### Noncompliant code example

```

print '1'  # Noncompliant

```

### Compliant solution

```

print('1')

```

## Introduction

This rule raises an issue when the print statement is used.
