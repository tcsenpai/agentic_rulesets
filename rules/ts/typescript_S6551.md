# Objects and classes converted or coerced to strings should define a "toString()" method

**Key:** `typescript:S6551`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `object`, `string`, `type-dependent`

## How To Fix

You can simply define a `toString()` method for the object or class.

#### Noncompliant code example

```

class Foo {};
const foo = new Foo();

foo + ''; // Noncompliant - evaluates to "[object Object]"
`Foo: ${foo}`; // Noncompliant - evaluates to "Foo: [object Object]"
foo.toString(); // Noncompliant - evaluates to "[object Object]"

```

#### Compliant solution

```

class Foo {
  toString() {
    return 'Foo';
  }
}
const foo = new Foo();

foo + '';
`Foo: ${foo}`;
foo.toString();

```

#### Noncompliant code example

```

const foo = {};
foo + ''; // Noncompliant - evaluates to "[object Object]"
`Foo: ${foo}`; // Noncompliant - evaluates to "Foo: [object Object]"
foo.toString(); // Noncompliant - evaluates to "[object Object]"

```

#### Compliant solution

```

const foo = {
  toString: () => {
    return 'Foo';
  }
}
foo + '';
`Foo: ${foo}`;
foo.toString();

```

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-base-to-string](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-base-to-string.mdx)

- 
MDN web docs - [`Object.prototype.toString()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/toString)

## Root Cause

When using an object in a string context, a developer wants to get the string representation of the state of an object, so obtaining `[object
Object]` is probably not the intended behaviour and might even denote a bug.

## Introduction

When calling `toString()` or coercing into a string an object that doesn’t implement its own `toString` method, it
returns `[object Object]` which is often not what was intended.
