# The ternary operator should not be used

**Key:** `typescript:S1774`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `brain-overload`

## Root Cause

Ternary expressions, while concise, can often lead to code that is difficult to read and understand, especially when they are nested or complex.
Prioritizing readability fosters maintainability and reduces the likelihood of bugs.
Therefore, they should be removed in favor of more explicit control structures, such as `if`/`else` statements, to improve the
clarity and readability of the code.

#### Noncompliant code example

```

function foo(a) {
  var b = (a === 'A') ? 'is A' : 'is not A'; // Noncompliant
  // ...
}

```

#### Compliant solution

```

function foo(a) {
  var b;
  if (a === 'A') {
    b = 'is A';
  }
  else {
    b = 'is not A';
  }
  // ...
}

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-ternary](https://eslint.org/docs/latest/rules/no-ternary)
