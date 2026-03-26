# Primitive types should be omitted from initialized or defaulted declarations

**Key:** `typescript:S3257`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `clumsy`, `finding`

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-inferrable-types](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-inferrable-types.mdx)

- 
TypeScript Documentation - [Type Inference](https://www.typescriptlang.org/docs/handbook/type-inference.html)

## Root Cause

TypeScript supports type inference, a mechanism that automatically infers the type of a variable based on its initial value. This means that if you
initialize a variable with a particular value, TypeScript will assume that this variable should always hold that type of value.

Unnecessarily verbose declarations and initializations make it harder to read the code and should be simplified. Therefore, type annotations should
be omitted from variable and parameter declarations when they can be easily inferred from the initialized or defaulted value.

## How To Fix

Omit explicit type annotations in declarations whenever the type can be inferred from the context.

#### Noncompliant code example

```

const n: number = 1; // Noncompliant, "number" can be omitted

function foo(s: string = "") {} // Noncompliant, "string" can be omitted

class Bar {
  b: boolean = true;  // Noncompliant, "boolean" can be omitted
}

```

#### Compliant solution

```

const n = 1;

function foo(s = "") {}

class Bar {
  b = true;
}

```
