# Calls should not be made to non-callable values

**Key:** `python:S5756`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: BLOCKER

**Tags:** `typing`

## Introduction

This rule raises an issue when a call is made to a non-callable object.

## Root Cause

In order to be callable, a Python class should implement the [`__call__`](https://docs.python.org/3/reference/datamodel.html#object.__call__) method. Thanks to this method, an instance of this
class will be callable as a function.

However, when making a call to a non-callable object, a `TypeError` will be raised.

In order to fix this issue, make sure that the object you are trying to call has a `__call__` method.

#### Noncompliant code example

```

class MyClass:
    pass

myvar = MyClass()
myvar()  # Noncompliant

none_var = None
none_var()  # Noncompliant

```

#### Compliant solution

```

class MyClass:
    def __call__(self):
        print("called")

myvar = MyClass()
myvar()

```

## Resources

### Documentation

  - [Python documentation - __call__ method](https://docs.python.org/3/reference/datamodel.html#object.__call__)
