# Function types should be preferred

**Key:** `typescript:S6598`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `function`, `type`

## Root Cause

TypeScript allows declaring the type of a function in two different ways:

- 
Function type: `() ⇒ number`

- 
Object type with a call signature: `{ (): number }`

The function type syntax is generally preferred for being more concise.

## How To Fix

Use a function type instead of an interface or object type literal with a single call signature.

#### Noncompliant code example

```

function apply(f: { (): string }): string {
  return f();
}

```

#### Compliant solution

```

function apply(f: () => string): string {
  return f();
}

```

#### Noncompliant code example

```

interface Foo {
  (): number;
}

```

#### Compliant solution

```

type Foo = () => number;

```

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [prefer-function-type](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/prefer-function-type.mdx)

- 
TypeScript Documentation - [Function Type
Expressions](https://www.typescriptlang.org/docs/handbook/2/functions.html#function-type-expressions)
