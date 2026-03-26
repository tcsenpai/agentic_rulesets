# "await" should not be used redundantly

**Key:** `typescript:S4326`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `es2017`, `redundant`

## Root Cause

An `async` function always wraps the return value in a `Promise`. Using `return await` is not required and comes
at an extra performance cost.
However, you might wish to keep it as it preserves the function call in the stack trace in case an error is thrown asynchronously.

### Noncompliant code example

```

async function foo() {
  // ...
}

async function bar() {
  // ...
  return await foo(); // Noncompliant
}

```

### Compliant solution

```

async function foo() {
  // ...
}

async function bar() {
  // ...
  return foo();
}

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-return-await](https://eslint.org/docs/latest/rules/no-return-await)
