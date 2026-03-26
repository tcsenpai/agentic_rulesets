# Functions should not contain too many return statements

**Key:** `python:S1142`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `brain-overload`

## Root Cause

Having too many return statements in a function increases the function’s essential complexity because the flow of execution is broken each time a
return statement is encountered. This makes it harder to read and understand the logic of the function.

### Noncompliant code example

With the default threshold of 3:

```

def fun():          # Noncompliant as there are 4 return statements
  if condition1:
    return True
  elif condition2:
    return False
  else:
    return True
  return False

```

## Parameters

### `max`
Maximum allowed return statements per function
- **Type:** INTEGER
- **Default:** `3`
