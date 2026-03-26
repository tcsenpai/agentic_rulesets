# Generators and comprehensions should be preferred over the usage of "map" and "lambda" when creating collection

**Key:** `python:S7505`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

## How To Fix

To fix this issue replace the `map(lambda …​)` construct with an equivalent generator expression or a list, set, or dictionary
comprehension.

  - Replace `map(lambda var: expression, iterable)` with the generator expression `(expression for var in iterable)`.

  - Replace `list(map(lambda var: expression, iterable))` with the list comprehension `[expression for var in iterable]`.

  - Replace `set(map(lambda var: expression, iterable))` with the set comprehension `{expression for var in iterable}`.

  - Replace `dict(map(lambda var: (key_expr, value_expr), iterable))` with the dictionary comprehension `{key_expr: value_expr for
  var in iterable}` .

```

nums = [1, 2, 3, 4]

list_map = list(map(lambda num: num * 2, nums)) # Noncompliant: the map and lambda function can be replaced by a list-comprehension

```

```

nums = [1, 2, 3, 4]

list_comp = [num * 2 for num in nums] # Compliant

```

## Resources

### Documentation

  - Python Documentation - [List Comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)

  - Python Documentation - [Generator Expressions](https://docs.python.org/3/tutorial/classes.html#generator-expressions)

  - Python Documentation - [map()](https://docs.python.org/3/library/functions.html#map)

  - Python Documentation - [Lambdas](https://docs.python.org/3/reference/expressions.html#lambda)

## Root Cause

The `map()` function applies a given function to each item of an iterable. When this function is a `lambda`, especially a
simple one, the resulting code can sometimes be less readable than its comprehension or generator expression equivalent. For example: A comprehension
like `[x * 2 for x in nums]` is more straightforward to read and understand at a glance than `list(map(lambda x: x * 2, nums))`.
The logic is more self-contained and doesn’t require mentally parsing the `map` and `lambda` separately.

Using `map()` could also have an impact on performance. While `map()` can be very efficient when used with built-in functions
or pre-defined functions written in C, the use of a Python `lambda` introduces function call overhead for each element in the iterable.

## Introduction

This rule raises an issue when a collection is created with the use of a `lambda` function inside of `map()`.
