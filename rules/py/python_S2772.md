# "pass" should not be used needlessly

**Key:** `python:S2772`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `confusing`

## Introduction

This rule raises an issue when a `pass` statement is redundant.

## Resources

### Documentation

  - Python Documentation - [The pass statement](https://docs.python.org/3/reference/simple_stmts.html#the-pass-statement)

## Root Cause

The use of a `pass` statement where it is not required by the syntax is redundant. It makes the code less readable and its intent
confusing.

To fix this issue, remove `pass` statements that do not affect the behaviour of the program.

#### Noncompliant code example

```

def foo(arg):
    print(arg)
    pass # Noncompliant: the `pass` statement is not needed as it does not change the behaviour of the program.

```

#### Compliant solution

```

def foo(arg):
    print(arg)

```
