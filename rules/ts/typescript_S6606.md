# Nullish coalescing should be preferred

**Key:** `typescript:S6606`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `es2020`, `nullish-coalescing`, `type-dependent`

## Root Cause

The nullish coalescing operator `??` allows providing a default value when dealing with `null` or `undefined`. It
only coalesces when the original value is `null` or `undefined`. Therefore, it is safer and shorter than relying upon chaining
logical `||` expressions or testing against `null` or `undefined` explicitly.

This rule reports when disjunctions (`||`) and conditionals (`?`) can be safely replaced with coalescing
(`??`).

The TSConfig needs to set `strictNullChecks` to `true` for the rule to work properly.

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [prefer-nullish-coalescing](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/prefer-nullish-coalescing.mdx)

- 
[MDN - Nullish coalescing](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Nullish_coalescing)

## How To Fix

Rewrite the logical expression `||` using `??` on the unchecked operands.

#### Noncompliant code example

```

function either(x: number | undefined, y: number) {
  return x || y;
}

```

#### Compliant solution

```

function either(x: number | undefined, y: number) {
  return x ?? y;
}

```

#### Noncompliant code example

```

function either(x: number | undefined, y: number) {
  return x !== undefined ? x : y;
}

```

#### Compliant solution

```

function either(x: number | undefined, y: number) {
  return x ?? y;
}

```
