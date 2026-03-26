# Builtins should not be shadowed by local variables

**Key:** `python:S5806`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `bad-practice`, `confusing`, `pitfall`

## Root Cause

Defining a variable with the same name as a built-in symbol will "shadow" it. That means that the builtin will no longer be accessible through its
original name, having locally been replaced by the variable.

Shadowing a builtin makes the code more difficult to read and maintain. It may also be a source of bugs as you can reference the builtin by
mistake.

It is sometimes acceptable to shadow a builtin to improve the readability of a public API or to support multiple versions of a library. In these
cases, benefits are greater than the maintainability cost. This should, however, be done with care.

It is generally not a good practice to shadow builtins with variables which are local to a function or method. These variables are not public and
can easily be renamed, thus reducing the confusion and making the code less error-prone.

#### Noncompliant code example

```

def a_function():
    int = 42  # Noncompliant; int is a builtin

```

#### Compliant solution

```

def a_function():
    value = 42

```

## Introduction

This rule raises an issue when the name of a local variable matches the name of a builtin.

## Resources

### Documentation

  - Python documentation - [Built-in Types](https://docs.python.org/3.8/library/stdtypes.html)

  - Python documentation - [Built-in Functions](https://docs.python.org/3/library/functions.html)
