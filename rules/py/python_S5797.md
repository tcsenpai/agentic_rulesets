# Constants should not be used as conditions

**Key:** `python:S5797`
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

  - Python documentation - [PEP 285 - Adding a bool type](https://www.python.org/dev/peps/pep-0285/)

  - Python documentation - [Python documentation - Truth Value
  Testing](https://docs.python.org/3/library/stdtypes.html#truth-value-testing)

## Introduction

This rule raises an issue when a constant expression is used as a condition in an `if`, `elif`, a conditional expression or
other boolean expressions.

## Root Cause

When a constant is used as a condition, either it has no effect on the execution flow and it can be removed, or some code will never be executed
and it is a bug.

#### Noncompliant code example

```

def foo():
    a = True
    if a: # Noncompliant: the condition is always true
      return 1
    else:
      return 2

```

#### Compliant solution

```

def foo():
    a = bar()
    if a:
      return 1
    else:
      return 2

```
