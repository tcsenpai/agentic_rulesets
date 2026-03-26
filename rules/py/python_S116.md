# Field names should comply with a naming convention

**Key:** `python:S116`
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

A naming convention in software development is a set of guidelines for naming code elements like variables, functions, and classes.

The goal of a naming convention is to make the code more readable and understandable, which makes it easier to maintain and debug. It also ensures
consistency in the code, especially when multiple developers are working on the same project.

This rule checks that field names match a provided regular expression.

Using the regular expression `^[_a-z][_a-z0-9]*$`, the noncompliant code below:

```

class MyClass:
  myField = 1

```

Should be replaced with:

```

class MyClass:
  my_field = 1

```

## Resources

### Documentation

  - Python Enhancement Proposals - [PEP8 - Naming Conventions](https://peps.python.org/pep-0008/#naming-conventions)

  - Wikipedia - [Naming Convention (programming)](https://en.wikipedia.org/wiki/Naming_convention_(programming))

## Parameters

### `format`
Regular expression used to check the field names against.
- **Type:** STRING
- **Default:** `^[_a-z][_a-z0-9]*$`
