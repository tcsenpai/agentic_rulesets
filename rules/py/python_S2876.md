# "__iter__" should return an iterator

**Key:** `python:S2876`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: BLOCKER

**Tags:** `pep`, `python3`

## Root Cause

An [iterable](https://docs.python.org/3/glossary.html#term-iterable) object is an object capable of returning its members one at a time.
To do so, it must define an `__iter__` method that returns an iterator.

The [iterator protocol](https://docs.python.org/3/library/stdtypes.html#iterator-types) specifies that, in order to be a valid iterator,
an object must define a `__next__` and an `__iter__` method (because iterators are also iterable).

Defining an `__iter__` method that returns anything else than an iterator will raise a `TypeError` as soon as the iteration
begins.

Note that [generators](https://docs.python.org/3/tutorial/classes.html#generators) and [generator expressions](https://docs.python.org/3/tutorial/classes.html#generator-expressions) have both `__next__` and
`__iter__` methods generated automatically.

## Introduction

This rule raises an issue when the object returned by `__iter__` is not a valid iterator.

## Resources

### Documentation

  - Python Documentation - [Iterator Types](https://docs.python.org/3/library/stdtypes.html#iterator-types)

  - PEP 234 - [Iterators](https://www.python.org/dev/peps/pep-0234/#python-api-specification)

## How To Fix

Make sure that the `__iter__` method returns a valid iterator.

#### Noncompliant code example

```

class MyIterable:
    def __init__(self, values):
        self._values = values

    def __iter__(self):
        return None  # Noncompliant: Not a valid iterator

```

#### Compliant solution

```

class MyIterable:
    def __init__(self, values):
        self._values = values

    def __iter__(self):
        return MyIterator(self._values)

class MyIterator:
    def __init__(self, values):
        self._values = values
        self._index = 0

    def __next__(self):
        if self._index >= len(self._values):
            raise StopIteration()
        value = self._values[self._index]
        self._index += 1
        return value

    def __iter__(self):
        return self

```
