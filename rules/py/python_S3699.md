# The output of functions that don't return anything should not be used

**Key:** `python:S3699`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `python3`

## Introduction

This rule raises an issue when a function call result is used, even though the function does not return anything.

## Root Cause

If a function does not return anything, it makes no sense to use its output. Specifically, passing it to another function, or assigning its
"result" to a variable is probably a bug because such functions return nothing, which is probably not what was intended.

#### Noncompliant code example

```

def foo():
  l = [1, 2, 3]
  result = l.append(42) # Noncompliant, `append` mutates list l
  return result

```

#### Compliant solution

```

def foo():
  l = [1, 2, 3]
  l.append(42)
  return l

```

## Resources

### Documentation

  - Python documentation - [Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
