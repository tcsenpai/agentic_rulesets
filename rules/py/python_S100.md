# Method names should comply with a naming convention

**Key:** `python:S100`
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

## Root Cause

Shared naming conventions allow teams to collaborate efficiently.

This rule raises an issue when a method name does not match a provided regular expression.

For example, with the default provided regular expression `^[a-z_][a-z0-9_]*$`, the method:

```

class MyClass:
    def MyMethod(a,b): # Noncompliant
        ...

```

should be renamed to

```

class MyClass:
    def my_method(a,b):
        ...

```

## Parameters

### `format`
Regular expression used to check the names against.
- **Type:** STRING
- **Default:** `^[a-z_][a-z0-9_]*$`
