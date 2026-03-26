# All code should be reachable

**Key:** `python:S1763`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `cwe`, `unused`

## Introduction

Once control flow has been moved out of the current code block, any subsequent statements become effectively unreachable.

## Root Cause

Jump statements (`return`, `break`, `continue`, and `raise`) move control flow out of the current code
block. So any statements that come after a jump are dead code.

### Noncompliant code example

```

def fun(a):
  i = 10
  return i + a       # Noncompliant
  i += 1             # this is never executed

```

### Compliant solution

```

def fun(a):
  i = 10
  return i + a

```

## Resources

- CWE - [CWE-561 - Dead Code](https://cwe.mitre.org/data/definitions/561)
