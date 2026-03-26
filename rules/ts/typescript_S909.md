# "continue" should not be used

**Key:** `typescript:S909`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `bad-practice`

## Root Cause

`continue` is an unstructured control flow statement. It makes code less testable, less readable and less maintainable. Structured
control flow statements such as `if` should be used instead.

### Noncompliant code example

```

  for (i = 0; i < 10; i++) {
    if (i == 5) {
      continue;  /* Noncompliant */
    }
    alert("i = " + i);
  }

```

### Compliant solution

```

  for (i = 0; i < 10; i++) {
    if (i != 5) {  /* Compliant */
      alert("i = " + i);
    }
  }

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-continue](https://eslint.org/docs/latest/rules/no-continue)
