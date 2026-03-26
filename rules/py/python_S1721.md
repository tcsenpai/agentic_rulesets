# Parentheses should not be used after certain keywords

**Key:** `python:S1721`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** DEPRECATED
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `deprecated`

## Root Cause

Parentheses are not required after the `assert`, `del`, `elif`, `except`, `for`,
`if`, `not`, `raise`, `return`, `while`, and `yield` keywords. Similarly,
parentheses are not required after `in` in a `for` loop. Using parentheses unnecessarily impairs readability, and therefore,
they should be omitted.

### Noncompliant code example

```

x = 1
while (x < 10):
    print "x is now %d" % (x)
    x += 1

```

### Compliant solution

```

x = 1
while x < 10:
    print "x is now %d" % (x)
    x += 1

```

## Introduction

This rule is deprecated; use [S5905](/organizations/kynesyslabs/rules?open=python%3AS5905&rule_key=python%3AS5905) instead.
