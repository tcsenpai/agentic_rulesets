# "yield" and "return" should not be used outside functions

**Key:** `python:S2711`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: BLOCKER

**Tags:** `pitfall`, `syntax`

## Resources

### Documentation

  - Python Documentation - [Yield
  expressions](https://docs.python.org/3/reference/expressions.html?highlight=yield#yield-expressions)

  - Python Documentation - [Return
  statement](https://docs.python.org/3/reference/simple_stmts.html?highlight=return%20tatement#the-return-statement)

## Root Cause

`yield` and `return` only make sense in the context of functions. Using them outside a function raises a
`SyntaxError`.

If the goal is to break out of a loop, use `break` instead of `return`.

#### Noncompliant code example

```

a = 1
while a < 3:
    if a % 2 == 0:
        return # Noncompliant: return is outside of a function
    a += 1

for n in range(5):
  yield n # Noncompliant: yield is outside of a function

```

#### Compliant solution

```

a = 1
while a < 3:
    if a % 2 == 0:
        break
    a += 1

def gen():
    for n in range(5):
      yield n

```

## Introduction

This rule raises an issue when `return` or `yield` are used outside of a function.
