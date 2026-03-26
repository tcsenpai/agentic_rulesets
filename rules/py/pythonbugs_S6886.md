# offset-naive datetime.time and datetime.datetime objects should not be compared with offset-aware ones

**Key:** `pythonbugs:S6886`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonbugs

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

## Introduction

This rule raises an issue when trying to perform comparison or arithmetic operations between `offset-naive` and
`offset-aware` Datetimes.

## How To Fix

Perform comparison or arithmetic operations only between offset-naive or only between offset-aware Datetimes.

#### Noncompliant code example

```

from datetime import datetime
from pytz import timezone

def compare_tz():
    dt1 = datetime.now(tz=timezone('America/New_York'))
    dt2 = datetime.now()

    if dt1 < dt2: # Noncompliant: TypeError: can't compare offset-naive and offset-aware datetimes
        ...

```

#### Compliant solution

```

from datetime import datetime
from pytz import timezone

def compare_tz():
    dt1 = datetime.now(tz=timezone('America/New_York'))
    dt2 = datetime.now(timezone.utc)

    if dt1 < dt2:
        ...

```

## Resources

### Documentation

  -  Python documentation - [Aware and Naive Objects](https://docs.python.org/3/library/datetime.html#aware-and-naive-objects)

## Root Cause

`datetime.datetime` and `datetime.time` objects may be categorized as "aware" or "naive" depending on whether or not they
include timezone information.

Comparison or arithmetic operations between `offset-naive` and `offset-aware` datetimes raise a `TypeError`.
