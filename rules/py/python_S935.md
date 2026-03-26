# Functions and methods should only return expected values

**Key:** `python:S935`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: BLOCKER

**Tags:** `cwe`, `typing`

## Resources

### Documentation

  - Python Data Model Documentation - [Special method
  names](https://docs.python.org/3/reference/datamodel.html#special-method-names)

  - Python Object Serialization Documentation - [Pickling Class
  Instances](https://docs.python.org/3/library/pickle.html#pickling-class-instances)

## How To Fix

Make sure to return a value of the same type as defined in the Python documentation for each special method.

#### Noncompliant code example

```

class MyClass:
    def __bool__(self):
        return 0 # Noncompliant: Return value of type bool here.

obj1 = MyClass()
print(bool(obj1)) # TypeError: __bool__ should return bool, returned int

```

#### Compliant solution

```

class MyClass:
    def __bool__(self):
        return False

obj1 = MyClass()
print(bool(obj1))

```

## Root Cause

Python allows developers to customize how code is interpreted by defining special methods (also called magic methods). For example, it is possible
to define an object’s own truthiness or falsiness by overriding `__bool__` method. It is invoked when the built-in `bool()`
function is called on the object. The `bool()` function returns `True` or `False` based on the truth value of the
object.

The Python interpreter will call these methods when performing the operation they’re associated with. Each special method expects a specific return
type. Calls to a special method will throw a `TypeError` if its return type is incorrect.

An issue will be raised when one of the following methods doesn’t return the indicated type:

  - `__bool__` method should return bool

  - `__index__` method should return integer

  - `__repr__` method should return string

  - `__str__` method should return string

  - `__bytes__` method should return bytes

  - `__hash__` method should return integer

  - `__format__` method should return string

  - `__getnewargs__` method should return tuple

  - `__getnewargs_ex__` method should return something which is of the form tuple(tuple, dict)

## Introduction

This rule raises an issue when a special method returns an object of an unexpected type.
