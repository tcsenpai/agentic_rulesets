# "<>" should not be used to test inequality

**Key:** `python:InequalityUsage`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `obsolete`

## Resources

### Documentation

  - Python Documentation: [Python 2.7 - Operators](https://docs.python.org/2.7/reference/lexical_analysis.html#operators)

## Root Cause

The operators `<>` and `!=` are equivalent. However, the `<>` operator is considered obsolete in
Python 2.7 and has been removed from Python 3. Therefore, it is recommended to use `!=` instead.

#### Noncompliant code example

```

return a <> b # Noncompliant: the operator "<>" is deprecated.

```

#### Compliant solution

```

return a != b

```

## Introduction

This rule raises an issue when the inequality operator `<>` is used.
