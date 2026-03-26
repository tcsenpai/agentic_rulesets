# Union type expressions should be preferred over "typing.Union" in type hints

**Key:** `python:S6546`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `typing`

## Resources

### Documentation

  - [PEP 604 - Allow writing union types as X | Y](https://peps.python.org/pep-0604/)

  - [Python documentation on union type expressions](https://docs.python.org/3/library/stdtypes.html#types-union)

## How To Fix

Replace usages of `typing.Union` with the union type syntax.

#### Noncompliant code example

```

from typing import Union

def foo(arg: Union[int, str]) -> Union[int, str]:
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

## Root Cause

Python 3.10 introduced a specific syntax using the "or" operator (`X | Y`) to represent a union of types. This syntax has the same
functionality as `typing.Union`, but it is more concise and easier to read.

Using `typing.Union` is more verbose and less convenient. It can also create inconsistencies when different parts of the codebase use
different syntaxes for the same type.
