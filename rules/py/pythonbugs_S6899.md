# datetime.datetime objects should not be compared with datetime.date objects

**Key:** `pythonbugs:S6899`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonbugs

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

## How To Fix

Make sure that comparison or arithmetic operations are performed between compatible types e.g. convert `datetime.datetime` to
`datetime.date` or vice versa.

#### Noncompliant code example

```

from datetime import datetime, date

dt = datetime.now()
d = date.today()

if dt < d: # Noncompliant: TypeError: can't compare datetime.datetime to datetime.date
    ...

```

#### Compliant solution

```

from datetime import datetime, date

dt = datetime.now()
d = date.today()

if dt.date() < d: # OK
    ...

```

## Root Cause

Despite the fact that the `datetime.datetime` is inherited from the `datetime.date` they are not compatible from comparison
and arithmetical operations perspective. Trying to compare a `datetime.datetime` with a `datetime.date` objects leads to a
`TypeError`.

## Introduction

This rule raises an issue when trying to perform comparison or arithmetic operations between `datetime.date` and
`datetime.datetime` objects.

## Resources

### Documentation

  -  Python documentation - [Datetime Objects](https://docs.python.org/3/library/datetime.html#datetime-objects) 

  -  Python documentation - [Date Objects](https://docs.python.org/3/library/datetime.html#date-objects)
