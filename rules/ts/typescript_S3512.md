# Template strings should be used instead of concatenation

**Key:** `typescript:S3512`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `clumsy`, `es2015`

## Root Cause

ECMAScript 2015 added the ability to use template literals instead of concatenation. Since their use is clearer and more concise, they are
preferred in environments that support ECMAScript 2015.

### Noncompliant code example

```

function sayHello(name) {
  console.log("hello " + name);  // Noncompliant
}

```

### Compliant solution

```

function sayHello(name) {
  console.log(`hello ${name}`);
}

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [prefer-template](https://eslint.org/docs/latest/rules/prefer-template)
