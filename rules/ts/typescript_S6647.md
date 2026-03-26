# Unnecessary constructors should be removed

**Key:** `typescript:S6647`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `es2015`

## Root Cause

If the class declaration does not include a constructor, one is automatically created, so there is no need to provide an empty constructor, or one
that just delegates to the parent class.

```

class Foo {
    constructor() {}  // Noncompliant, empty
}

class Bar extends Foo {
    constructor(params) { // Noncompliant: just delegates to the parent
        super(params);
    }
}

```

Instead, you can safely remove the empty constructor without affecting the functionality.

```

class Foo {}

class Bar extends Foo {}

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-useless-constructor](https://eslint.org/docs/latest/rules/no-useless-constructor)

- 
MDN web docs - [constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/constructor)
