# Enum member values should be either all initialized or none

**Key:** `typescript:S6572`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

## How To Fix

Either assign a value to all enum members or none of them, or assign a number literal to the first enum member only.

#### Noncompliant code example

```

enum Digit {
   Zero,
   One,
   ...
   Nine = 9
}

```

#### Compliant solution

```

enum Digit {
    Zero,
    One,
    ...
    Nine
}

```

#### Noncompliant code example

```

enum RGB {
   Red,
   Green,
   Blue = 0b000000000000000011111111
}

```

#### Compliant solution

```

enum RGB {
   Red   = 0b111111110000000000000000,
   Green = 0b000000001111111100000000,
   Blue  = 0b000000000000000011111111
}

```

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [prefer-enum-initializers](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/prefer-enum-initializers.mdx)

- 
TypeScript Documentation - [Enums](https://www.typescriptlang.org/docs/handbook/enums.html)

## Root Cause

TypeScript provides enums to allow developers to define a set of named constants under a common type. These enum constants can be assigned values,
but it is not mandatory to assign all of them. Those that are not assigned get default values in increasing order starting from zero. As a result,
assigning only a subset of enum members can be misleading. For numeric enums in particular, that would create a gap in the numerical order, which
could lead to unfortunate bugs. In addition, adding more members or moving around existing ones might change their values.

This rule raises an issue whenever an enum assigns a subset of its members, unless the first member only is assigned a numerical literal.

```

enum Key {
    Up = 1,
    Down,
    Left,
    Right
}

```
