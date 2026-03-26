# Loops should not contain more than a single "break" or "continue" statement

**Key:** `typescript:S135`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** FOCUSED (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `brain-overload`

## Root Cause

The use of `break` and `continue` statements increases the complexity of the control flow and makes it harder to understand
the program logic.
In order to keep a good program structure, they should not be applied more than once per loop.

This rule reports an issue when there is more than one `break` or `continue` statement in a loop.
The code should be refactored to increase readability if there is more than one.

### Noncompliant code example

```

for (var i = 1; i <= 10; i++) {  // Noncompliant - 2 continue - one might be tempted to add some logic in between
  if (i % 2 == 0) {
    continue;
  }

  if (i % 3 == 0) {
    continue;
  }

  alert("i = " + i);
}

```
