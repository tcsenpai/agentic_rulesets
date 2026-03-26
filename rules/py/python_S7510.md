# The "sorted" function call should not be passed to the "reversed" function as an argument

**Key:** `python:S7510`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

## Resources

### Documentation

  - Python reference documentation - [sorted](https://docs.python.org/3/library/functions.html#sorted)

  - Python reference documentation - [reversed](https://docs.python.org/3/library/functions.html#reversed)

## How To Fix

Use the `reverse` parameter of the `sorted()` function to sort in descending order instead of using
`reversed()`.

#### Noncompliant code example

```

data = [3, 1, 4, 1, 5, 9]
result = reversed(sorted(data)) # Noncompliant

```

#### Compliant solution

```

data = [3, 1, 4, 1, 5, 9]
result = sorted(data, reverse=True)

```

## Introduction

This rule raises an issue when the `reversed()` function is called with a `sorted()` as an argument.

## Root Cause

The `sorted()` function has a `reverse` parameter that provides the same functionality as the `reversed()`
function.
