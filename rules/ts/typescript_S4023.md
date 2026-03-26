# Interfaces should not be empty

**Key:** `typescript:S4023`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-empty-interface](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-empty-interface.mdx)

## Root Cause

An empty interface is equivalent to an empty object ('{}'). Normally you cannot directly assign an object literal to a type when the object literal
contains more properties than are specified in the type. But in the case of an empty interface, this check is not done, and such assignments will be
successful. The result is highly likely to confuse maintainers.

### Noncompliant code example

```

interface A {}  // Noncompliant

```

### Compliant solution

```

interface A {
  foo: number;
}

```

### Exceptions

No issue is raised if the empty interface extends a [TypeScript utility
type](https://www.typescriptlang.org/docs/handbook/utility-types.html).

```

interface A {
  foo: number;
  bar: string;
}

interface B extends Pick<A, 'foo'> {}

```
