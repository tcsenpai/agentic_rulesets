# Non-null assertions should not be used

**Key:** `typescript:S2966`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `unpredictable`

## Root Cause

The point of declaring an optional property or parameter is to make explicit the fact that it might contain no valid value, i.e. `null`
or `undefined`. Using a non-null assertion (the `!.` operator) will lead to a runtime error if the optional does contain
`null` or `undefined`. Even if the value is tested first, it’s still considered a bad practice to use a non-null
assertion.

### Noncompliant code example

```

function doTheThing(foo?: Foo) {
  let s = foo!.bar;  // Noncompliant
}

```

### Compliant solution

```

function doTheThing(foo?: Foo) {
  if (foo) {
    let s = foo.bar;
  }
}

```

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-non-null-assertion](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-non-null-assertion.mdx)
