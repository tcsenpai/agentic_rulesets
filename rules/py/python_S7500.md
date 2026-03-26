# Comprehensions only used to copy should be replaced with the respective constructor calls

**Key:** `python:S7500`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

## Introduction

This rule raises an issue when a comprehension is used to only copy a collection. Instead, the respective constructor should be used.

## Root Cause

Python comprehensions are a concise way to create new collections while transforming or filtering elements. However, using a comprehension that
copies elements from one collection to another without any transformation is less readable than using the respective constructor directly.

Therefore, when a comprehension is only copying elements, use the appropriate constructor instead:

  - Replace `[x for x in iterable]` with `list(iterable)`

  - Replace `{x for x in iterable}` with `set(iterable)`

  - Replace `{k: v for k, v in iterable.items()}` with `dict(iterable)`

## Resources

### Documentation

  - Python Documentation - [dict()](https://docs.python.org/3/library/stdtypes.html#dict)

  - Python Documentation - [list()](https://docs.python.org/3/library/stdtypes.html#list)

  - Python Documentation - [set()](https://docs.python.org/3/library/stdtypes.html#set)

## How To Fix

Replace comprehensions that copy elements from one collection to another with the respective constructor.

#### Noncompliant code example

```

some_list = [1, 2, 3, 2]
[x for x in some_list] # Noncompliant

```

#### Compliant solution

```

some_list = [1, 2, 3, 2]
list(some_list) # Compliant

```
