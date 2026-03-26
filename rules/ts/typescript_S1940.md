# Boolean checks should not be inverted

**Key:** `typescript:S1940`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `pitfall`

## Root Cause

It is needlessly complex to invert the result of a boolean comparison. The opposite comparison should be made instead.

### Noncompliant code example

```

if (!(a === 2)) { ... }  // Noncompliant

```

### Compliant solution

```

if (a !== 2) { ... }

```
