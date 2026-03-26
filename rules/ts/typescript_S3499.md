# Shorthand object properties should be grouped at the beginning or end of an object declaration

**Key:** `typescript:S3499`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `convention`, `es2015`

## Root Cause

Grouping all the shorthand declarations together in an object makes the declaration as a whole more readable. This rule accepts shorthand
declarations grouped at either the beginning or end of an object.

### Noncompliant code example

```

let obj1 = {
  foo,
  a: 1,
  color,  // Noncompliant
  b: 2,
  judyGarland  // Noncompliant
}

```

### Compliant solution

```

let obj1 = {
  foo,
  color,
  judyGarland,
  a: 1,
  b: 2
}

```

or

```

let obj1 = {
  a: 1,
  b: 2,
  foo,
  color,
  judyGarland
}

```
