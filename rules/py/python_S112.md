# "Exception" and "BaseException" should not be raised

**Key:** `python:S112`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `cwe`, `error-handling`

## Root Cause

Raising instances of [`Exception`](https://docs.python.org/3/library/exceptions.html#Exception) and [`BaseException`](https://docs.python.org/3/library/exceptions.html#BaseException) will have a negative impact on any code trying
to catch these exceptions.

From a consumer perspective, it is generally a best practice to only catch exceptions you intend to handle. Other exceptions should ideally not be
caught and let to propagate up the stack trace so that they can be dealt with appropriately. When a generic exception is thrown, it forces consumers
to catch exceptions they do not intend to handle, which they then have to re-raise.

Besides, when working with a generic type of exception, the only way to distinguish between multiple exceptions is to check their message, which is
error-prone and difficult to maintain. Legitimate exceptions may be unintentionally silenced and errors may be hidden.

For instance, if an exception such as `SystemExit` is caught and not re-raised, it will prevent the program from stopping.

When raising an exception, it is therefore recommended to raising the most specific exception possible so that it can be handled intentionally by
consumers.

## Resources

### Documentation

  - Python Documentation - [Built-in exceptions](https://docs.python.org/3/library/exceptions.html#BaseException)

  - PEP 352 - [Required Superclass for Exceptions](https://www.python.org/dev/peps/pep-0352/#exception-hierarchy-changes)

## How To Fix

To fix this issue, make sure to throw specific exceptions that are relevant to the context in which they arise. It is recommended to either:

  - Raise a specific [Built-in exception](https://docs.python.org/3/library/exceptions.html) when one matches. For example
  `TypeError` should be raised when the type of a parameter is not the one expected.

  - Create a custom exception class deriving from `Exception` or one of its subclasses.

#### Noncompliant code example

```

def check_value(value):
    if value < 0:
        raise BaseException("Value cannot be negative") # Noncompliant: this will be difficult for consumers to handle

```

#### Compliant solution

```

def check_value(value):
    if value < 0:
        raise ValueError("Value cannot be negative") # Compliant

```

## Introduction

This rule raises an issue when a generic exception (such as `Exception` or `BaseException`) is raised.
