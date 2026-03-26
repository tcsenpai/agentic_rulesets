# Identity operators should not be used with dissimilar types

**Key:** `python:S3403`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: BLOCKER

**Tags:** `confusing`, `pitfall`, `typing`

## Resources

### Documentation

  - Python documentation - [Identity comparisons](https://docs.python.org/3/reference/expressions.html#is-not)

## Root Cause

Operators [`is`](https://docs.python.org/3/reference/expressions.html#is-not) and [`is not`](https://docs.python.org/3/reference/expressions.html#is-not) check if their operands point to the same instance, thus
they will always return respectively `False` and `True` when they are used to compare objects of different types.

#### Noncompliant code example

```

a = 1
b = "1"
value = a is b  # Noncompliant. Always False
value = a is not b  # Noncompliant. Always True

```

#### Compliant solution

```

a = 1
b = 1
value = a is b
value = a is not b

```

## Introduction

This rule raises an issue when an identity comparison operator is used to compare objects of different types.
