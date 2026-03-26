# Variables, classes and functions should be either defined or imported

**Key:** `python:S5953`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: BLOCKER

**Tags:** `suspicious`

## Root Cause

Variables, Classes and functions should not be undefined, otherwise the code will fail with a NameError.

### Noncompliant code example

```

my_var # Noncompliant (variable is never defined)

def noncompliant():
    foo()  # Noncompliant
    MyClass()  # Noncompliant

```

### Compliant solution

```

from mod import my_var

my_var

def compliant():
    foo = sum
    foo()

    class MyClass:
        pass
    MyClass()

```
