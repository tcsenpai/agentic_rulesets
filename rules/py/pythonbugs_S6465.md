# Unpacking should be done with the same number of elements of the iterable.

**Key:** `pythonbugs:S6465`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonbugs

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

## Resources

### Documentation

  -  Python Documentation - [Tuples and Sequences](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences)

## Root Cause

In Python, the unpacking assignment is a powerful feature that allows you to assign multiple values to multiple variables in a single
statement.

The basic rule for the unpacking assignment is that the number of variables on the left-hand side must be equal to the number of elements in the
iterable. If this is not respected, a `ValueError` will be produced at runtime.

#### Noncompliant code example

```

def foo(param):
  ls = [1, 2, 3]
  x, y = ls # Noncompliant: 'ls' contains more elements than there are variables on the left-hand side

```

#### Compliant solution

```

def foo(param):
  ls = [1, 2, 3]
  x, y, z = ls

```

## Introduction

This rule raises an issue when the number of variables on the left-hand side of an assignment operator (=) doesn’t match the number of elements in
the iterable on the right-hand side.
