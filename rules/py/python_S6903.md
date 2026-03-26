# Using timezone-aware "datetime" objects should be preferred over using "datetime.datetime.utcnow" and "datetime.datetime.utcfromtimestamp"

**Key:** `python:S6903`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: HIGH
- **MAINTAINABILITY**: MEDIUM

**Tags:** `datetime`, `pitfall`

## How To Fix

To fix this issue, prefer the usage of a timezone-aware datetime.

#### Noncompliant code example

```

from datetime import datetime

datetime.utcnow() # Noncompliant

timestamp = 1571595618.0
datetime.utcfromtimestamp(timestamp) # Noncompliant

```

#### Compliant solution

```

from datetime import datetime, timezone

datetime.now(timezone.utc) # Compliant

timestamp = 1571595618.0
datetime.fromtimestamp(timestamp, timezone.utc) # Compliant

```

## Root Cause

Python’s `datetime` API provide several different ways to create `datetime` objects. One possibility is the to use
`datetime.datetime.utcnow` or `datetime.datetime.utcfromtimestamp` functions. The issue with these two functions is they are not
time zone aware, even if their name would suggest otherwise.

Using these functions could cause issue as they may not behave as expected, for example:

```

from datetime import datetime
timestamp = 1571595618.0
date = datetime.utcfromtimestamp(timestamp)
date_timestamp = date.timestamp()

assert timestamp == date_timestamp

```

This assertion will fail if the system locale is not set to UTC. For this reason these 2 functions are deprecated in Python 3.12.

## Introduction

This rule raises an issue when the functions `datetime.datetime.utcnow` or `datetime.datetime.utcfromtimestamp` are used.

## Resources

### Documentation

  - Python documentation - [utcnow reference](https://docs.python.org/3/library/datetime.html#datetime.datetime.utcnow)

  - Python documentation - [utcfromtimestamp
  reference](https://docs.python.org/3/library/datetime.html#datetime.datetime.utcfromtimestamp)

### Articles & blog posts

  - Paul Ganssle blog - [Stop using utcnow and utcfromtimestamp](https://blog.ganssle.io/articles/2019/11/utcnow.html)
