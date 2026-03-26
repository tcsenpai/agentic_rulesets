# Classes should not be empty

**Key:** `typescript:S2094`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `clumsy`

## Root Cause

Using an empty class serves no purpose and can hinder the readability of the code.

```

class Foo {
  static bar() {
    // ...
  }
}

```

## Introduction

There is no good excuse for an empty class. If it’s being used simply as a common extension point, it should be replaced with an
`interface`. If it was stubbed in as a placeholder for future development it should be fleshed-out. In any other case, it should be
eliminated.

Additionally, one shouldn’t use a class to define exclusively static methods. Instead one can use a module, or better, export each function
separately.

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-extraneous-class](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-extraneous-class.mdx)

## How To Fix

You can export the functions that you wish to make available.

```

export function bar()  {
  // ...
}

```

#### Noncompliant code example

```

class Foo { // Noncompliant
  static bar() {
    // ...
  }
}

```

#### Compliant solution

```

export function bar() {
  // ...
}

```

#### Noncompliant code example

```

class DoAndLog { // Noncompliant
  constructor () {
    console.log('I\'m done!');
  }
}

```

#### Compliant solution

```

function doAndLog() {
  console.log('I\'m done!');
}

```
