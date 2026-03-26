# "for" loop increment clauses should modify the loops' counters

**Key:** `typescript:S1994`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `confusing`

## Root Cause

It can be extremely confusing when a `for` loop’s counter is incremented outside of its increment clause. In such cases, the
increment should be moved to the loop’s increment clause if at all possible.

### Noncompliant code example

```

for (i = 0; i < 10; j++) { // Noncompliant
  // ...
  i++;
}

```

### Compliant solution

```

for (i = 0; i < 10; i++, j++) {
  // ...
}

```

Or

```

for (i = 0; i < 10; i++) {
  // ...
  j++;
}

```
