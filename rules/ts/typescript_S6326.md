# Regular expressions should not contain multiple spaces

**Key:** `typescript:S6326`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `regex`, `type-dependent`

## Root Cause

Multiple spaces in a regular expression can make it hard to tell how many spaces should be matched. It’s more readable to use only one space
and then indicate with a quantifier how many spaces are expected.

### Noncompliant code example

```

const pattern = /Hello,   world!/;

```

### Compliant solution

```

const pattern = /Hello, {3}world!/;

```
