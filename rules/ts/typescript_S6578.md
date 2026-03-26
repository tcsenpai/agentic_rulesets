# Enum values should be unique

**Key:** `typescript:S6578`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

## Root Cause

TypeScript allows assigning values to enum members. However, it does not enforce uniqueness between the values of such members. As a result,
assigning the same value to different members is possible.

The rule raises issues on duplicate values because they are misleading and can lead to bugs that are hard to track down.

## How To Fix

Assign a unique value for each enum member or don’t assign any values.

#### Noncompliant code example

```

enum E {
  X = 0,
  Y = 0,
}

```

#### Compliant solution

```

enum E {
  X = 0,
  Y = 1,
}

```

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-duplicate-enum-values](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-duplicate-enum-values.mdx)

- 
TypeScript Documentation - [Enums](https://www.typescriptlang.org/docs/handbook/enums.html)
