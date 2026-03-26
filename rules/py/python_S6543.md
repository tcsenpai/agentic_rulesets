# Type hints of generic types should specify their type parameters

**Key:** `python:S6543`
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

Add the missing type parameters to this generic type.

#### Noncompliant code example

```

def print_list(numbers: list) -> None:
    for n in numbers:
        print(n)

```

#### Compliant solution

```

def print_list(numbers: list[int]) -> None:
    for n in numbers:
        print(n)

```

## Root Cause

Generic types, such as `list` or `dict` accept type arguments to specify the type of elements contained in the list or the
keys and values in the dictionary.

If a generic type is used without a type argument, the type arguments will implicitly assumed to be `Any`. This makes the type hint less
informative and makes the contract of the function or variable annotated with the type hint more difficult to understand.

Furthermore, incomplete type hints can hinder IDE autocompletion and code insight capabilities of static analyis tools.

## Resources

### Documentation

  - [Python documentation on generic collections](https://docs.python.org/3/library/typing.html#generic-concrete-collections)

  - [Built-in generic types](https://mypy.readthedocs.io/en/stable/builtin_types.html#generic-types)
