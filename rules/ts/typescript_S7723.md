# Built-in constructors should be called consistently with or without "new"

**Key:** `typescript:S7723`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: LOW
- **MAINTAINABILITY**: LOW

**Tags:** `convention`

## Introduction

This rule raises an issue when built-in constructors are called without the `new` keyword (except for `String`,
`Number`, `Boolean`, `Symbol`, and `BigInt` which should not use `new`).

## Root Cause

JavaScript allows calling most built-in constructors both with and without the `new` keyword, but this inconsistency can lead to
confusion and unexpected behavior.

For most built-in constructors like `Array`, `Object`, `Date`, `Map`, etc., both `Array()`
and `new Array()` work the same way. However, using `new` makes the intent clearer - you are creating a new instance of an
object. This consistency helps other developers understand your code better.

There are important exceptions: `String`, `Number`, `Boolean`, `Symbol`, and `BigInt` should
NOT use `new`. When called without `new`, these functions convert values to primitive types. When called with `new`,
they create wrapper objects instead of primitives, which is rarely what you want and can cause unexpected behavior in comparisons and type checks.

For example, `new String('hello')` creates a String object, while `String('hello')` creates a primitive string. The object
version behaves differently in boolean contexts and equality comparisons.

### What is the potential impact?

Inconsistent constructor usage reduces code readability and maintainability. Using `new` with primitive wrapper constructors
(`String`, `Number`, `Boolean`) creates wrapper objects that can cause subtle bugs in equality comparisons and type
checks, potentially leading to unexpected application behavior.

### How to fix?

Add the `new` keyword when calling built-in constructors (except for primitive wrapper constructors).

#### Non-compliant code example

```

const list = Array(10); // Noncompliant
const now = Date(); // Noncompliant
const map = Map([['foo', 'bar']]); // Noncompliant

```

#### Compliant code example

```

const list = new Array(10);
const now = new Date();
const map = new Map([['foo', 'bar']]);

```

### Exceptions

No issue is raised when `Object()` is called with one or more arguments. Calling `Object(value)` is a type coercion pattern
that converts the value to an object, preserving existing objects while wrapping primitives. This is semantically different from `new
Object()` which creates a new empty object, and is a common pattern in polyfills and utility code.

```

const obj = Object(value); // Compliant - type coercion
const wrapped = Object(this); // Compliant - commonly used in polyfills

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [new-for-builtins](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/new-for-builtins.md)

- 
MDN - new operator - [Documentation about the new operator in
JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new)

- 
MDN - String constructor - [Documentation
about String constructor and the difference between primitive strings and String objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/String)

- 
MDN - Primitive vs Object - [Explanation of
primitive values vs objects in JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Data_structures#primitive_values)
