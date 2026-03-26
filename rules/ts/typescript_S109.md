# Magic numbers should not be used

**Key:** `typescript:S109`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `brain-overload`

## Root Cause

Magic numbers make the code more complex to understand as it requires the reader to have knowledge about the global context to understand the
number itself.
Their usage may seem obvious when writing the code, but it may not be the case for another developer or later once the context faded away.
-1, 0, and 1 are not considered magic numbers.

### Exceptions

- 
the following numbers used in arithmetic operations: -1, 0, 1, as well as powers of 2 and 10

- 
time-related constants such as 24 and 60 are excluded

- 
numbers used in JSX elements are excluded

- 
enum values, default values, and other assignments are excluded

- 
arguments to `parseInt()` and `JSON.stringify()` are excluded

- 
numbers used in bitwise operations are excluded

## How To Fix

Replacing them with a constant allows us to provide a meaningful name associated with the value.
Instead of adding complexity to the code, it brings clarity and helps to understand the context and the global meaning.

#### Noncompliant code example

```

function doSomething() {
  for (let i = 0; i < 4; i++) { // Noncompliant, 4 is a magic number
    // ...
  }
}

```

#### Compliant solution

```

function doSomething() {
  const numberOfCycles = 4;
  for (let i = 0; i < numberOfCycles; i++) { // Compliant
    // ...
  }
}

```

## Introduction

A magic number is a hard-coded numerical value that may lack context or meaning. They should not be used because they can make the code less
readable and maintainable.

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-magic-numbers](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-magic-numbers.mdx)
