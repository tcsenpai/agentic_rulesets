# Type assertions should use "as"

**Key:** `typescript:S4137`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `confusing`

## Root Cause

Type assertion can be done in two ways: with `as MyType` or with `<MyType>`. But since there is an ambiguity in the
latter when using JSX and there is no ambiguity in the former, `as` is preferred.

### Noncompliant code example

```

var foo = <any>"foo";  // Noncompliant

```

### Compliant solution

```

var foo = "foo" as any;

```

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [consistent-type-assertions](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/consistent-type-assertions.mdx)
