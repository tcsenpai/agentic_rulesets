# Function parameters should have type hints

**Key:** `python:S6540`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `convention`, `typing`

## How To Fix

Add a type hint to the function parameter.

#### Noncompliant code example

```

def hello(name) -> str:
    return 'Hello ' + name

```

#### Compliant solution

```

def hello(name: str) -> str:
    return 'Hello ' + name

```

## Root Cause

Being a dynamically typed language, the Python interpreter only does type checking during runtime. Getting the typing right is important as certain
operations may result in a `TypeError`.

Type hints can be used to clarify the expected parameters of a function, enabling developers to better document its contract. Applying them
consistently makes the code easier to read and understand.

In addition, type hints allow some development environments to offer better autocompletion and improve the precision of static analysis tools.

## Resources

### Documentation

  - [Python3 documentation on type hints](https://docs.python.org/3/library/typing.html)

  - [PEP-484 - Type Hints](https://peps.python.org/pep-0484)

  - [Cheat sheet on type annotations as part of the mypy documentation](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html)
