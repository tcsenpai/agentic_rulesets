# A subclass should not be in the same "except" statement as a parent class

**Key:** `python:S5713`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `bad-practice`, `error-handling`, `unused`

## Root Cause

In Python it is possible to catch multiple types of exception in a single `except` statement using a tuple of the exceptions.

Repeating an exception class in a single `except` statement will not fail but it does not have any effect. Either the exception class is
not the one which should be caught, or it is duplicated code which should be removed.

Having a subclass and a parent class in the same `except` statement does not provide any benefit either. It is enough to keep only the
parent class.

#### Noncompliant code example

```

try:
    ...
except (TypeError, TypeError):  # Noncompliant: duplicated code or incorrect exception class.
    print("Foo")

try:
    ...
except (NotImplementedError, RuntimeError):  # Noncompliant: NotImplementedError inherits from RuntimeError.
    print("Foo")

```

#### Compliant solution

```

try:
    ...
except (TypeError, ValueError):
    print("Foo")

try:
    ...
except RuntimeError:
    print("Foo")

```

## Introduction

This rule raises an issue when an exception class is duplicated in an `except` statement, or when an exception class has a parent class
in the same `except` statement.

## Resources

### Documentation

  - Python Documentation - [Handling Exceptions](https://docs.python.org/3/tutorial/errors.html#handling-exceptions)

  - Python Documentation - [Exception hierarchy](https://docs.python.org/3/library/exceptions.html#exception-hierarchy)
