# Custom Exception classes should inherit from "Exception" or one of its subclasses

**Key:** `python:S5709`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `bad-practice`, `convention`

## Introduction

This rule raises an issue when a class derives from one of the following exception classes: `BaseException`,
`KeyboardInterrupt`, `SystemExit` or `GeneratorExit`.

## Root Cause

[`SystemExit`](https://docs.python.org/3/library/exceptions.html#SystemExit) is raised when [`sys.exit()`](https://docs.python.org/3/library/sys.html#sys.exit) is called. [`KeyboardInterrupt`](https://docs.python.org/3/library/exceptions.html#KeyboardInterrupt) is raised when the user asks the program
to stop by pressing interrupt keys. Both exceptions are expected to propagate up until the application stops.

In order to avoid catching `SystemExit` and `KeyboardInterrupt` by mistake, [PEP-352](https://www.python.org/dev/peps/pep-0352/#exception-hierarchy) created the root class `BaseException` from which
`SystemExit`, `KeyboardInterrupt` and `Exception` derive. Thus developers can use `except Exception:`
without preventing the software from stopping.

The `GeneratorExit` class also derives from `BaseException` as it is not really an error and is not supposed to be caught by
user code.

As said in [Python’s documentation](https://docs.python.org/3/library/exceptions.html#BaseException), user-defined exceptions are not
supposed to inherit directly from `BaseException`. They should instead inherit from `Exception` or one of its subclasses.

#### Noncompliant code example

```

class MyException(BaseException):  # Noncompliant
    pass

```

#### Compliant solution

```

class MyException(Exception):
    pass

```

## Resources

### Documentation

  - PEP 352 – [Required Superclass for Exceptions](https://www.python.org/dev/peps/pep-0352/#exception-hierarchy-changes)

  - Python Documentation - [BaseException class](https://docs.python.org/3/library/exceptions.html#BaseException)
