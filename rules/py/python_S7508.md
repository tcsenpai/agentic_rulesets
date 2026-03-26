# Redundant collection functions should be avoided

**Key:** `python:S7508`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

## Introduction

This rule raises an issue when the functions `list()`, `tuple()`, `set()`, `sorted()`, or
`reversed()` are unnecessarily wrapped around each other’s return values or used to convert values that don’t require conversion.

## Resources

### Documentation

  - Python Documentation - [list](https://docs.python.org/3/library/stdtypes.html#list)

  - Python Documentation - [tuple](https://docs.python.org/3/library/stdtypes.html#tuple)

  - Python Documentation - [set](https://docs.python.org/3/library/stdtypes.html#set)

  - Python Documentation - [sorted](https://docs.python.org/3/library/functions.html#sorted)

  - Python Documentation - [reversed](https://docs.python.org/3/library/functions.html#reversed)

## How To Fix

When the outer function is given a collection but could have been given an iterable, the unnecessary conversion should be removed. For example, in
`sorted(list(iterable))`, the outer `sorted()` function can accept an iterable directly, so the inner `list()` call
is redundant and should be removed.

When the function `sorted()` is wrapped with `list()`, remove this conversion operation, since `sorted()` already
returns a list.

#### Noncompliant code example

```

iterable = (3, 1, 4, 1)

sorted_of_list = list(sorted(iterable)) # Noncompliant

```

#### Compliant solution

```

iterable = (3, 1, 4, 1)

sorted_of_list = sorted(iterable)

```

## Root Cause

Python’s built-in functions for processing iterables such as `list()`, `tuple()`, `set()`, `sorted()`,
and `reversed()` are designed to accept any iterable as input. When these functions are unnecessarily nested within each other, it creates
redundant operations that add unnecessary computational overhead by creating intermediate data structures, decrease code readability and make the
intention less clear, and waste memory by duplicating data structures temporarily.
