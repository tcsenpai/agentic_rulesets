# Backticks should not be used

**Key:** `python:BackticksUsage`
**Type:** CODE_SMELL
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: BLOCKER

**Tags:** `python3`

## Root Cause

In Python 2, backticks are a deprecated alias for `repr()`. The syntax was removed in Python 3. To make the transition to Python 3
easier, they should not be used anymore.

### Noncompliant code example

```

return `num`  # Noncompliant

```

### Compliant solution

```

return repr(num)

```

## Introduction

This rule raises an issue when backticks are used instead of `repr`.
