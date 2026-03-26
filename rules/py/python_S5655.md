# Arguments given to functions should be of an expected type

**Key:** `python:S5655`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `suspicious`, `typing`

## Resources

### Documentation

  - Python documentation - [builtins](https://docs.python.org/3/library/functions.html#built-in-funcs)

  - Python documentation - [typing — Support for type hints](https://docs.python.org/3/library/typing.html)

  - PEP 484 - [Type Hints](https://www.python.org/dev/peps/pep-0484/)

## Root Cause

The CPython interpreter does not check types of arguments when functions are called. However, a function can express the type it expects for each
argument in its documentation or by using [Type Hints](https://www.python.org/dev/peps/pep-0484/). While the code may initially work as
intended, not respecting the contract of an API may lead to bugs later when its implementation evolves or when type checks are added (i.e. with
`isinstance`).

This rule also checks argument types for built-in functions.

### Noncompliant code example

```

def func(var: str):
    pass

func(42)  # Noncompliant: 42 is not of type str.

round("not a number")  # Noncompliant: the builtin function round requires a number as first parameter.

```

### Compliant solution

```

def func(var: str):
    pass

func("42")

round(1.2)

```

## Introduction

This rule raises an issue when a function or method is called with an argument of a different type than the one described in its type
annotations.
