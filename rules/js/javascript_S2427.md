# The base should be provided to "parseInt"

**Key:** `javascript:S2427`
**Type:** BUG
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **RELIABILITY**: LOW

**Tags:** `user-experience`

## Root Cause

The `parseInt` function has two versions, one that takes a base value as a second argument, and one that does not. Unfortunately using
the single-arg version can result in unexpected results on older browsers.

### Noncompliant code example

```

parseInt("010");  // Noncompliant; pre-2013 browsers may return 8

```

### Compliant solution

```

parseInt("010", 10);

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [radix](https://eslint.org/docs/latest/rules/radix)
