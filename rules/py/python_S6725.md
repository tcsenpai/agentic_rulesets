# Equality checks should not be made against "numpy.nan"

**Key:** `python:S6725`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: BLOCKER

**Tags:** `numpy`

## Introduction

This rule raises an issue when an equality check is made against `numpy.nan`.

## Resources

### Documentation

  - NumPy API Reference - [numpy.nan](https://numpy.org/doc/stable/reference/constants.html#numpy.nan)

  - NumPy API Reference - [numpy.isnan()](https://numpy.org/doc/stable/reference/generated/numpy.isnan.html)

## Root Cause

The `numpy.nan` is a floating point representation of Not a Number (NaN) used as a placeholder for undefined or missing values in
numerical computations.

Equality checks of variables against `numpy.nan` in NumPy will always be `False` due to the special nature of
`numpy.nan`. This can lead to unexpected and incorrect results.

Instead of standard comparison the `numpy.isnan()` function should be used.

#### Noncompliant code example

```

import numpy as np

x = np.nan

if x == np.nan: # Noncompliant: always False
    ...

```

#### Compliant solution

```

import numpy as np

x = np.nan

if np.isnan(x):
   ...

```
