# Fields that are only assigned in the constructor should be "readonly"

**Key:** `typescript:S2933`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `confusing`, `type-dependent`

## Root Cause

`readonly` fields can only be assigned in a class constructor. If a class has a field that’s not marked `readonly` but
is only set in the constructor, it could cause confusion about the field’s intended use. To avoid confusion, such fields should be marked
`readonly` to make their intended use explicit, and to prevent future maintainers from inadvertently changing their use.

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [prefer-readonly](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/prefer-readonly.mdx)

- 
TypeScript Documentation - [readonly](https://www.typescriptlang.org/docs/handbook/2/classes.html#readonly)

## How To Fix

Mark the given field with the `readonly` modifier.

#### Noncompliant code example

```

class Person {
  private birthYear: number; // Noncompliant

  constructor(birthYear: number) {
    this.birthYear = birthYear;
  }
}

```

#### Compliant solution

```

class Person {
  private readonly birthYear: number;

  constructor(birthYear: number) {
    this.birthYear = birthYear;
  }
}

```
