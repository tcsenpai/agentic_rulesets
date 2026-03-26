# Binary expressions should not always return the same value

**Key:** `typescript:S6638`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

## Root Cause

An expression that always produces the same result, regardless of the inputs, is unnecessary and likely indicates a programmer’s error. This
can come from

- 
confusing operator precedence

- 
expecting strict equality between different types

- 
expecting objects to be compared by value

- 
expecting empty objects to be `false` or `null`

- 
mistyping `>=` for `⇒`

This can also happen when you put an assignment in a logical sub-expression. While not strictly a bug, this practice is confusing and should be
avoided.

## Introduction

Comparisons that always evaluate to true or to false, logical expressions that either always or never short-circuit and comparisons to a newly
constructed object should not be used.

## How To Fix

Review the code around the issue to find out why the expression always produces the same result. Pay attention to the operator precedence,
comparing objects of different types, and comparing objects by reference (not by value!).

#### Noncompliant code example

```

!foo == null;
a + b ?? c;
x === [];
(foo=0) && bar;

```

#### Compliant solution

```

foo != null;
a + (b ?? c);
x.length === 0;

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-constant-binary-expression](https://eslint.org/docs/latest/rules/no-constant-binary-expression)
