# Property getters and setters should come in pairs

**Key:** `typescript:S2376`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `pitfall`

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [accessor-pairs](https://eslint.org/docs/latest/rules/accessor-pairs)

## Root Cause

When an object is created with a setter for a property but without a getter for that property, the property is inaccessible and is thus
useless.

This rule also enforces the reverse situation (getter but no setter).

### Noncompliant code example

```

var obj = {
    set foo(value) {
        this.fooval = value;
    }
};

```

### Compliant solution

```

var obj = {
    set foo(value) {
        this.fooval = value;
    },
    get foo() {
        return this.fooval;
    }
};

```

or

```

var obj = {
    setFoo(value) {    // a standard method, not a setter
        this.fooval = value;
    }
};

```

## Parameters

### `getWithoutSet`
Reports on getters without setters.
- **Type:** BOOLEAN
- **Default:** `false`
