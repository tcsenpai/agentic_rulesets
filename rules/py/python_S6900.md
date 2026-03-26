# Numpy weekmask should have a valid value

**Key:** `python:S6900`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: MEDIUM
- **MAINTAINABILITY**: HIGH
- **SECURITY**: LOW

**Tags:** `datetime`, `numpy`

## Resources

### Documentation

  - Numpy documentation - [Business Day
  Functionality](https://numpy.org/doc/stable/reference/arrays.datetime.html#business-day-functionality)

  - Numpy documentation - [Custom Weekmasks](https://numpy.org/doc/stable/reference/arrays.datetime.html#custom-weekmasks)

## Introduction

This rule raises an issue when a `numpy` weekmask format is incorrect.

## Root Cause

To allow a datetime to be used in contexts where only certain days of the week are valid, NumPy includes a set of business day functions.
`Weekmask` is used to customize valid business days.

`Weekmask` can be specified in several formats:

  1. As an array of 7 `1` or `0` values, e.g. `[1, 1, 1, 1, 1, 0, 0]`

  2. As a string of 7 `1` or `0` characters, e.g. `"1111100"`

  3. As a string with abbreviations of valid days from this list: `Mon Tue Wed Thu Fri Sat Sun`, e.g. `"Mon Tue Wed Thu
  Fri"`

Setting an incorrect `weekmask` leads to `ValueError`.

## How To Fix

Provide a `weekmask` with correct values.

#### Noncompliant code example

```

import numpy as np

offset = np.busday_offset('2012-05', 1, roll='forward', weekmask='01') # Noncompliant: ValueError

```

#### Compliant solution

```

import numpy as np

offset = np.busday_offset('2012-05', 1, roll='forward', weekmask='0111100') # OK

```
