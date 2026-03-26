# Function constructors should not be used

**Key:** `javascript:S3523`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** DEPRECATED
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-new-func](https://eslint.org/docs/latest/rules/no-new-func)

- 
OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

## Introduction

This rule is deprecated; use [S1523](/organizations/kynesyslabs/rules?open=javascript%3AS1523&rule_key=javascript%3AS1523) instead.

## Root Cause

In addition to being obtuse from a syntax perspective, function constructors are also dangerous: their execution evaluates the constructor’s
string arguments similar to the way `eval` works, which could expose your program to random, unintended code which can be both slow and a
security risk.

In general it is better to avoid it altogether, particularly when used to parse JSON data. You should use ECMAScript 5’s built-in JSON
functions or a dedicated library.

### Noncompliant code example

```

var obj =  new Function("return " + data)();  // Noncompliant

```

### Compliant solution

```

var obj = JSON.parse(data);

```

### Exceptions

Function calls where the argument is a string literal (e.g. `(Function('return this'))()`) are ignored.
