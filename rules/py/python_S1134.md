# Track uses of "FIXME" tags

**Key:** `python:S1134`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `cwe`

## Resources

### Documentation

  - CWE - [CWE-546 - Suspicious Comment](https://cwe.mitre.org/data/definitions/546)

## Root Cause

`FIXME` tags are commonly used to mark places where a bug is suspected, but which the developer wants to deal with later.

Sometimes the developer will not have the time or will simply forget to get back to that tag.

This rule is meant to track those tags and to ensure that they do not go unnoticed.

```

def divide(numerator, denominator):
  return numerator / denominator              # FIXME denominator value might be 0

```
