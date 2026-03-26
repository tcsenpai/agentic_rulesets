# Class names should comply with a naming convention

**Key:** `python:S101`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** IDENTIFIABLE (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `convention`

## Resources

### Documentation

  - [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/#class-names)

  - [Wikipedia: Snake case](https://en.wikipedia.org/wiki/Snake_case)

## Root Cause

Shared naming conventions allow teams to collaborate efficiently.

This rule raises an issue when a class name does not match a provided regular expression.

The default regular expression allows the "CapWords" convention and the "snake_case" in lowercase. The style guide PEP-8 recommends using the
"CapWords" convention in every case but also accepts the "snake_case" convention when the class is primarily used as a callable (ex: decorator,
context manager, etc…​).

For example, with the default provided regular expression `^_?([A-Z_][a-zA-Z0-9]*|[a-z_][a-z0-9_]*)$`, the classes:

```

class myClass:  # Noncompliant
   ...

class my_CONTEXT_manager:  # Noncompliant
    def __enter__(self):
        pass
    def __exit__(self, type, value, traceback):
        pass

```

should be renamed to

```

class MyClass:
   ...

class my_context_manager:
    def __enter__(self):
        pass
    def __exit__(self, type, value, traceback):
        pass

```

## Parameters

### `format`
Regular expression used to check the class names against
- **Type:** STRING
- **Default:** `^_?([A-Z_][a-zA-Z0-9]*|[a-z_][a-z0-9_]*)$`
