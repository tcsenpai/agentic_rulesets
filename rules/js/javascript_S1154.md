# Results of operations on strings should not be ignored

**Key:** `javascript:S1154`
**Type:** BUG
**Severity:** MAJOR
**Status:** DEPRECATED
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `type-dependent`

## Root Cause

Doing an operation on a string without using the result of the operation is useless and is certainly due to a misunderstanding.

### Noncompliant code example

```

var str = "..."
str.toUpperCase(); // Noncompliant

```

### Compliant solution

```

var str = "..."
str = str.toUpperCase();

```

## Introduction

This rule is deprecated; use [S2201](/organizations/kynesyslabs/rules?open=javascript%3AS2201&rule_key=javascript%3AS2201) instead.
