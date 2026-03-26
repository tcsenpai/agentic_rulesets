# "as const" assertions should be preferred

**Key:** `typescript:S6590`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `assertion`

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [prefer-as-const](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/prefer-as-const.mdx)

- 
TypeScript Documentation - [Literal types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#literal-types)

## Root Cause

TypeScript provides two ways to tell the compiler that a literal value should be typed as a literal type like `42` rather than the
primitive one `number`:

- 
`as const` tells TypeScript to infer the literal type automatically

- 
`as T` where `T` denotes a literal type to instruct TypeScript to infer the literal type explicitly

In practice, `as const` is preferred because the type checker doesn’t need re-typing the literal value.

Therefore, the rule flags occurrences of explicit literal types that can be replaced with an `as const` assertion.

## How To Fix

Replace the explicit literal type assertion with `as const`.

#### Noncompliant code example

```

class Foo {
  public static foo: 42 = 42; // Noncompliant

  // ...
}

```

#### Compliant solution

```

class Foo {
  public static foo = 42 as const;

  // ...
}

```

#### Noncompliant code example

```

let foo = { bar: 'baz' as 'baz' };

```

#### Compliant solution

```

let foo = { bar: 'baz' as const };

```
