# Any should not be used as a type hint

**Key:** `python:S6542`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `bad-practice`, `convention`, `typing`

## How To Fix

Replace this use of `Any` with a more specific type hint.

#### Noncompliant code example

```

def foo(arg: Any) -> Any:
    if isinstance(arg, int):
        return arg + 1
    else:
        return arg.upper()

```

#### Compliant solution

```

def foo(arg: int | str) -> int | str:
    if isinstance(arg, int):
        return arg + 1
    else:
        return arg.upper()

```

## Resources

### Documentation

  - [Python3 documentation on Any](https://docs.python.org/3/library/typing.html#the-any-type)

  - [Mypy documentation on the Any type](https://mypy.readthedocs.io/en/stable/kinds_of_types.html#the-any-type)

## Root Cause

The type hint `Any` represents any possible Python type, on which all operations are possible. This conveys the information that all
operations could be possible on a value annotated with `Any`, making the value dynamically-typed.

`Any` as a type hint provides no information about the expected type of the variable or parameter, essentially losing the benefits of
type hinting. This can make the code less clear and harder to understand and will reduce the code insight capabilities of IDEs and static analysis
tools.
