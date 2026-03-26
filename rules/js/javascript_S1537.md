# Trailing commas should not be used

**Key:** `javascript:S1537`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** DEPRECATED
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** FORMATTED (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

## Resources

### Documentation

- 
[ESLint Stylistic](https://eslint.style/) - Rule [comma-dangle](https://eslint.style/rules/comma-dangle)

## Root Cause

Most browsers parse and discard a meaningless, trailing comma. Unfortunately, that’s not the case for Internet Explorer below version 9,
which throws a meaningless error. Therefore trailing commas should be eliminated.

### Noncompliant code example

```

var settings = {
    'foo'  : oof,
    'bar' : rab,    // Noncompliant - trailing comma
};

```

### Compliant solution

```

var settings = {
    'foo'  : oof,
    'bar' : rab
};

```

## Introduction

This rule is deprecated, and will eventually be removed.
