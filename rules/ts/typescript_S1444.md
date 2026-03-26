# Public "static" fields should be read-only

**Key:** `typescript:S1444`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** MODULAR (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `cwe`

## Root Cause

Public `static` fields in TypeScript should be declared as `readonly` to prevent them from being modified after their initial
assignment. This is a good practice because it makes the code safer by preventing accidental changes to these fields, which could lead to bugs that
are hard to detect.

```

class MyClass {
    static myField = 42; // Noncompliant
}

```

To fix this, declare your static field with the `readonly` qualifier.

```

class MyClass {
    static readonly myField = 42;
}

```

## Resources

### Documentation

- 
TypeScript Documentation - [readonly properties](https://www.typescriptlang.org/docs/handbook/2/objects.html#readonly-properties)
