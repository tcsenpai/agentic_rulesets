# Method overloads should be grouped together

**Key:** `typescript:S4136`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** FORMATTED (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `convention`

## Root Cause

For clarity, all overloads of the same method should be grouped together. That lets both users and maintainers quickly understand all the current
available options.

### Noncompliant code example

```

interface MyInterface {
  doTheThing(): number;
  doTheOtherThing(): string;
  doTheThing(str: string): string;  // Noncompliant
}

```

### Compliant solution

```

interface MyInterface {
  doTheThing(): number;
  doTheThing(str: string): string;
  doTheOtherThing(): string;
}

```

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [adjacent-overload-signatures](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/adjacent-overload-signatures.mdx)
