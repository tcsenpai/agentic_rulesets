# Statements should be on separate lines

**Key:** `javascript:S122`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** DEPRECATED
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** FORMATTED (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

## Root Cause

Putting multiple statements on a single line lowers the code readability and makes debugging the code more complex.

```

foo(); bar(); // Noncompliant

```

Write one statement per line to improve readability.

```

foo();
bar();

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [max-statements-per-line](https://eslint.org/docs/latest/rules/max-statements-per-line)

## Introduction

This rule is deprecated, and will eventually be removed.
