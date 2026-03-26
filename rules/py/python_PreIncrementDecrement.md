# Increment and decrement operators should not be used

**Key:** `python:PreIncrementDecrement`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `convention`

## Introduction

This rule raises an issue when a pre/post increment or decrement operator is used.

## Root Cause

Python has no pre/post increment/decrement operator. For instance, `x++` and `x--` will fail to parse. More importantly,
`++x` and `--x` will do nothing. To increment a number, simply write `x += 1`.

#### Noncompliant code example

```

++x # Noncompliant: pre and post increment operators do not exist in Python.

x-- # Noncompliant: pre and post decrement operators do not exist in Python.

```

#### Compliant solution

```

x += 1

x -= 1

```
