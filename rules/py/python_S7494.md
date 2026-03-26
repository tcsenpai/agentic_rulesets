# Comprehensions should be used instead of constructors around generator expressions

**Key:** `python:S7494`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

## Root Cause

Using `list()`, `set()`, or `dict()` around a generator expression is redundant when a corresponding comprehension
can directly express the same operation. Comprehensions are clearer, more concise, and often more readable than the equivalent constructor/generator
expression combination.

This principle applies to all three built-in collection types: `list`, `set`, and `dict`:

  - Use `[f(x) for x in foo]` instead of `list(f(x) for x in foo)`

  - Use `{f(x) for x in foo}` instead of `set(f(x) for x in foo)`

  - Use `{k: v for k, v in items}` instead of `dict((k, v) for k, v in items)`

### Exceptions

If the generator expression doesn’t filter or modify the collection, the rule does not raise. For example, `list(x for x in foo)` is
simply copying the iterable `foo` into a list, which is equivalent to `list(foo)` and covered by a different rule.

## Resources

### Documentation

  - Python Documentation - [List Comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)

  - Python Documentation - [Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)

  - Python Documentation - [Sets](https://docs.python.org/3/tutorial/datastructures.html#sets)

## How To Fix

Replace the collection constructor with the appropriate comprehension syntax.

#### Noncompliant code example

```

def f(x):
    return x * 2

list(f(x) for x in range(5))  # Noncompliant

```

#### Compliant solution

```

def f(x):
    return x * 2

[f(x) for x in range(5)] # Compliant

```

## Introduction

This rule raises an issue when `list()`, `set()` or `dict()` is unnecessarily used around a generator
expression.
