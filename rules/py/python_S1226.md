# Function parameters initial values should not be ignored

**Key:** `python:S1226`
**Type:** BUG
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **RELIABILITY**: LOW

**Tags:** `suspicious`

## Root Cause

While it is technically correct to assign to parameters from within function bodies, doing so before the parameter value is read is likely a bug.
Instead, initial values of parameters should be, if not treated as read-only, then at least read before reassignment.

### Noncompliant code example

```

def foo(strings, param):
    param = 1  # NonCompliant

```
