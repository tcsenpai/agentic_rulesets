# Comparison to None should not be constant

**Key:** `python:S5727`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `suspicious`

## Resources

### Documentation

  - Python documentation - [Identity comparisons](https://docs.python.org/3/reference/expressions.html#is-not)

  - Python documentation - [`__eq__` operator](https://docs.python.org/3/reference/datamodel.html#object.__eq__)

## Root Cause

Checking if a variable or parameter is `None` should only be done when you expect that it can be `None`. Doing so when the
variable is always `None` or never `None` is confusing at best. At worse, there is a bug and the variable is not updated
properly.

This rule raises an issue when expressions `X is None`, `X is not None`, `X == None` or `X != None` are
constant, i.e. `X` is always None or never None.

#### Noncompliant code example

```

def foo():
    my_var = None
    if my_var == None:  # Noncompliant: always True.
        ...

```

#### Compliant solution

```

def foo(my_var):
    if my_var == None:
        ...

```

## Introduction

This rule raises an issue when a comparison to `None` is invariant.
