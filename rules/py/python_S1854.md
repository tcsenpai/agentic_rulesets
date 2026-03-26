# Unused assignments should be removed

**Key:** `python:S1854`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `cwe`, `unused`

## How To Fix

Remove the unnecessary assignment, then test the code to make sure that the right-hand side of a given assignment had no side effects (e.g. a
method that writes certain data to a file and returns the number of written bytes).

#### Noncompliant code example

```

def func(a, b, compute):
    i = a + b  # Noncompliant; calculation result not used before value is overwritten
    i = compute()
    return i

```

#### Compliant solution

```

def func(a, b, compute):
    i = a + b
    i += compute()
    return i

```

## Resources

### Standards

  - CWE - [CWE-563 - Assignment to Variable without Use ('Unused Variable')](https://cwe.mitre.org/data/definitions/563)

### Related rules

  - [S1763](/organizations/kynesyslabs/rules?open=python%3AS1763&rule_key=python%3AS1763) - All code should be reachable

  - [S3516](/organizations/kynesyslabs/rules?open=python%3AS3516&rule_key=python%3AS3516) - Functions returns should not be invariant

  - [S3626](/organizations/kynesyslabs/rules?open=python%3AS3626&rule_key=python%3AS3626) - Jump statements should not be redundant

## Root Cause

Dead stores refer to assignments made to local variables that are subsequently never used or immediately overwritten. Such assignments are
unnecessary and don’t contribute to the functionality or clarity of the code. They may even negatively impact performance. Removing them enhances code
cleanliness and readability. Even if the unnecessary operations do not do any harm in terms of the program’s correctness, they are - at best - a waste
of computing resources.

### Exceptions

This rule ignores initializations to `-1`, `0`, `1`, `None`, `True`, `False` and
`""`. No issue will be raised on unpacked variables.
