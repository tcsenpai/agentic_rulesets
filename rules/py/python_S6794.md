# Type aliases should be declared with a "type" statement

**Key:** `python:S6794`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `typing`

## Resources

### Documentation

  - Python Documentation - [The type statement](https://docs.python.org/3.12/reference/simple_stmts.html#type)

  - Python 3.12 Release Notes - [PEP 695: Type Parameter
  Syntax](https://docs.python.org/3.12/whatsnew/3.12.html#pep-695-type-parameter-syntax)

## How To Fix

Use a `type` statement to declare the `TypeAlias` instead of using a regular assignment.

#### Noncompliant code example

```

from typing import TypeAlias

MyStringAlias: TypeAlias = str # Noncompliant: this TypeAlias can be more concise with the help of the type statement.

_T = TypeVar("_T")
MyGenericAlias: TypeAlias = list[_T]  # Noncompliant: the type statement can help replace both the TypeVar and the TypeAlias statements.

```

#### Compliant solution

```

type MyStringAlias = str # Compliant

type MyGenericAlias[T] = list[T]  # Compliant

```

## Introduction

This rule raises an issue when a type alias is declared outside of a `type` statement.

## Root Cause

Since Python 3.12 the keyword `type` is used to defined type aliases. It replaces the following construct:

```

from typing import TypeAlias, TypeVar

_T = TypeVar("_T")

MyTypeAlias: TypeAlias = set[_T]

```

Using the `type` statement to define type aliases allows for a more concise code and thus better readability. This also makes it
possible to declutter the code, as imports from the `typing` module (`TypeAlias` and `TyperVar`) can be removed.

```

type MyTypeAlias[T] = set[T]

```

### Exceptions

This rule will only raise an issue when the Python version of the analyzed project is set to 3.12 or higher.
