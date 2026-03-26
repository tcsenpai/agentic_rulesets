# Function names should comply with a naming convention

**Key:** `python:S1542`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** IDENTIFIABLE (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `convention`, `pep`

## Resources

### Documentation

  - PEP8 - [Function and Variable Names](https://peps.python.org/pep-0008/#function-and-variable-names)

## Introduction

This rule raises an issue when a function name doesn’t respect the naming convention.

## Root Cause

Shared coding conventions allow teams to collaborate efficiently. This rule checks that all function names match a provided regular expression.

According to PEP8, function names should be lowercase, with words separated by underscores as necessary to improve readability. This convention is
known as "snake_case." For example: `calculate_area`, `print_hello`, `process_data`

To fix this, respect the naming convention for the function. The default naming convention is snake case, as recommended by PEP8. Other naming
conventions can be defined through the `format` rule parameter.

#### Noncompliant code example

With the default provided regular expression: `^[a-z_][a-z0-9_]*$`

```

def MyFunction(a,b):
    ...

```

#### Compliant solution

```

def my_function(a,b):
    ...

```

## Parameters

### `format`
Regular expression used to check the names against.
- **Type:** STRING
- **Default:** `^[a-z_][a-z0-9_]*$`
