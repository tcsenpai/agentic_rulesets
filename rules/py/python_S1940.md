# Boolean checks should not be inverted

**Key:** `python:S1940`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `pitfall`

## Root Cause

It is needlessly complex to invert the result of a boolean comparison. The opposite comparison should be made instead.

### Noncompliant code example

```

if not a == 2:        # Noncompliant
    b = not i < 10    # Noncompliant

```

### Compliant solution

```

if a != 2 :
    b = i >= 10

```
