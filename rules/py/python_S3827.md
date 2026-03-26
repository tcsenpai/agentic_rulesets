# Variables, classes and functions should be defined before being used

**Key:** `python:S3827`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **RELIABILITY**: BLOCKER

**Tags:** `pitfall`, `python3`

## Root Cause

Variables, Classes and functions should be defined before they are used, otherwise the code will fail.

### Noncompliant code example

```

def noncompliant():
    foo()  # Noncompliant
    foo = sum

    func()  # Noncompliant
    def func():
        pass

    MyClass()  # Noncompliant
    class MyClass:
        pass

```

### Compliant solution

```

def compliant():
    foo = sum
    foo()

    def func():
        pass
    func()

    class MyClass:
        pass
    MyClass()

```
