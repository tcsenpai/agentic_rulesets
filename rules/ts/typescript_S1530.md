# Function declarations should not be made within blocks

**Key:** `typescript:S1530`
**Type:** BUG
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: LOW

**Tags:** `cross-browser`, `user-experience`

## Root Cause

While most script engines support function declarations within blocks, from browser to browser, the implementations are inconsistent with each
other.

### Noncompliant code example

```

if (x) {
  function foo() {} //foo is hoisted in Chrome, Firefox and Safari, but not in Edge.
}

```

### Compliant solution

```

if (x) {
  const foo = function() {}
}

```
