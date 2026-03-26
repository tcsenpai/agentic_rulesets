# Control structures should use curly braces

**Key:** `typescript:S121`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `pitfall`

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [curly](https://eslint.org/docs/latest/rules/curly)

## Introduction

Control structures are code statements that impact the program’s control flow (e.g., if statements, for loops, etc.)

## Root Cause

While not technically incorrect, the omission of curly braces can be misleading and may lead to the introduction of errors during maintenance.

In the following example, the two calls seem to be attached to the `if` statement, but only the first one is, and
`checkSomething` will always be executed:

```

if (condition)  // Noncompliant
  executeSomething();
  checkSomething();

```

Adding curly braces improves the code readability and its robustness:

```

if (condition) {
  executeSomething();
  checkSomething();
}

```

The rule raises an issue when a control structure has no curly braces.
