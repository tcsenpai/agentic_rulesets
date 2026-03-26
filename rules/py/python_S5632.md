# Raised Exceptions must derive from BaseException

**Key:** `python:S5632`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: BLOCKER

**Tags:** `error-handling`, `python3`

## Resources

### Documentation

  - [Python documentation - Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)

  - [PEP 352 - Required Superclass for Exceptions](https://www.python.org/dev/peps/pep-0352/#exception-hierarchy-changes)

## Root Cause

Attempting to raise an object which does not derive from `BaseException` will raise a `TypeError`.

If you are about to create a custom exception class, note that custom exceptions should inherit from `Exception`, rather than
`BaseException`.

`BaseException` is the base class for all built-in exceptions in Python, including system-exiting exceptions like
`SystemExit` or `KeyboardInterrupt`, which are typically not meant to be caught. On the other hand, `Exception` is
intended for exceptions that are expected to be caught, which is generally the case for user-defined exceptions. See [PEP 352](https://www.python.org/dev/peps/pep-0352/#exception-hierarchy-changes) for more information.

To fix this issue, make sure that the object you’re attempting to raise inherits from `BaseException`.

#### Noncompliant code example

```

raise "Something went wrong"  # Noncompliant: a string is not a valid exception

class A:
    pass

raise A  # Noncompliant: A does not inherit from Exception

```

#### Compliant solution

```

class MyError(Exception):
    pass

raise MyError("Something went wrong")
raise MyError

```

**Note**: *In Python 2 it is possible to raise old-style classes but this shouldn’t be done in order to be compatible with Python
3.*

## Introduction

This rule raises an issue when an object which doesn’t derive from `BaseException` is raised.
