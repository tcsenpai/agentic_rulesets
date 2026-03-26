# Default type parameters should be omitted

**Key:** `typescript:S4157`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** DISTINCT (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `clumsy`, `type-dependent`

## Root Cause

There’s no reason to repeat a default type unless it is early in a list and other, non-default types come after it. Instead, leave it out and
only supply type when it is something other than the default.

### Noncompliant code example

```

function foo<N = number, S = string>() {}
foo<number, string>();  // Noncompliant; both types redundant
foo<string, string>();  // Noncompliant; 2nd string is redundant
foo<number, number>();  // Ignored; number is redundant but required

```

### Compliant solution

```

function foo<N = number, S = string>() {}
foo();
foo<string>();
foo<number, number>();

```

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-unnecessary-type-arguments](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-unnecessary-type-arguments.mdx)
