# Enum members should not mix value types

**Key:** `typescript:S6583`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `enum`, `type-dependent`

## Root Cause

TypeScript provides both numeric and string-based enums. Members of enums can be assigned strings, numbers, both, or none, which default to numbers
starting from zero. Although it is possible to mix the types of enum member values, it is generally considered confusing and a bad practice.

Enum members should be consistently assigned values of the same type, that is, strings or numbers.

## How To Fix

Either assign all enum members with values of the same type or none of them.

#### Noncompliant code example

```

enum Color {
    Red, // 0 by default
    Green = 1,
    Blue = "blue"
}

```

#### Compliant solution

```

enum Color {
    Red = "red",
    Green = "green",
    Blue = "blue"
}

```

#### Noncompliant code example

```

enum Status {
    SYN = 0,
    SYN_ACK,
    ACK = "ack"
}

```

#### Compliant solution

```

enum Direction {
    SYN,
    SYN_ACK,
    ACK
}

```

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-mixed-enums](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-mixed-enums.mdx)

- 
TypeScript Documentation - [Enums](https://www.typescriptlang.org/docs/handbook/enums.html)
