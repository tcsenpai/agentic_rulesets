# "strict" mode should be used with caution

**Key:** `typescript:S1539`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `cross-browser`, `user-experience`

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [strict](https://eslint.org/docs/latest/rules/strict)

## Root Cause

Even though it may be a good practice to enforce JavaScript strict mode, doing so could result in unexpected behaviors on browsers that do not
support it yet. Using this feature should therefore be done with caution and with full knowledge of the potential consequences on browsers that do not
support it.

### Noncompliant code example

```

function strict() {
  'use strict';
}

```
