# Instance and class methods should have at least one positional parameter

**Key:** `python:S5719`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: BLOCKER

**Tags:** `python3`, `syntax`

## Resources

### Documentation

  - [Method Objects](https://docs.python.org/3.11/tutorial/classes.html#method-objects) - Python Method Objects

  - [Class Method](https://docs.python.org/3.11/library/functions.html?highlight=classmethod#classmethod) - Python Class Method

## Introduction

This rule raises an issue when an instance or a class method does not have at least one positional parameter.

## How To Fix

Adding `self` as the first parameter of an instance method or `cls` as the first parameter of a class method will resolve the
issue.

#### Noncompliant code example

```

class MyClass:
    def instance_method():  # Noncompliant: "self" parameter is missing.
        print("instance_method")

    @classmethod
    def class_method():  # Noncompliant: "cls" parameter is missing.
        print("class_method")

```

#### Compliant solution

```

class MyClass:
    def instance_method(self):
        print("instance_method")

    @classmethod
    def class_method(cls):
        print("class_method")

    @staticmethod
    def static_method():
        print("static_method")

```

### Pitfalls

Note that `__new__` and `__init_subclass__` take a class as first argument even thought they are not decorated with
`@classmethod`.

## Root Cause

Every instance method is expected to have at least one positional parameter. This parameter will reference the object instance on which the method
is called. Calling an instance method which doesn’t have at least one parameter will raise a `TypeError`. By convention, this first
parameter is usually named `self`.

Class methods, i.e. methods annotated with `@classmethod`, also require at least one parameter. The only differences is that they will
receive the class itself instead of a class instance. By convention, this first parameter is usually named `cls`.

### Exceptions

Static methods (methods annotated with the `@staticmethod` decorator) do not require any positional parameter. This rule will not raise
an issue on them.
