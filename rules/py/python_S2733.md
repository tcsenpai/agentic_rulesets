# "__exit__" should accept type, value, and traceback arguments

**Key:** `python:S2733`
**Type:** BUG
**Severity:** BLOCKER
**Status:** DEPRECATED
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: BLOCKER

**Tags:** `pitfall`

## Introduction

This rule is deprecated; use [S5722](/organizations/kynesyslabs/rules?open=python%3AS5722&rule_key=python%3AS5722) instead.

## Root Cause

The `__exit__` method is invoked with four arguments: self, type, value and traceback. Leave one of these out of the method declaration
and the result will be a `TypeError` at runtime.

### Noncompliant code example

```

class MyClass:
   def __enter__(self):
       pass
   def __exit__(self, exc_type, exc_val):  # Noncompliant
       pass

```
