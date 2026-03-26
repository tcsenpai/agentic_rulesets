# Redundant pairs of parentheses should be removed

**Key:** `python:S1110`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `confusing`

## Root Cause

Parentheses can disambiguate the order of operations in complex expressions and make the code easier to understand.

```

a = (b * c) + (d * e) # Compliant: the intent is clear.

```

Redundant parentheses are parenthesis that do not change the behavior of the code, and do not clarify the intent. They can mislead and complexify
the code. They should be removed.

### Noncompliant code example

```

return ((3))        # Noncompliant
return ((x + 1))    # Noncompliant
x = ((y / 2)) + 1   # Noncompliant

```

### Compliant solution

```

return 3
return (3)
return x + 1
return (x + 1)
x = y / 2 + 1
x = (y / 2) + 1

```
