# Strict equality operators should not be used with dissimilar types

**Key:** `javascript:S3403`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `type-dependent`

## Root Cause

The strict equality operator in JavaScript is represented by three equal signs (`===`), the strict inequality with (`!==`).
It is used to compare two values for equality, but with an important difference from the regular equality operator (`==`). The strict
equality operator compares both value and type, while the regular equality operator only compares values after performing type coercion if
necessary.

The problem with using the strict equality operator (`===`)  with operands of dissimilar types lies in the way JavaScript handles the
comparison. When you use `===` to compare two values of different types, it will always return false since their types are different,
regardless of whether the values could be considered equal under certain conditions.

#### Noncompliant code example

```

let a = 8;
let b = "8";

if (a === b) { // Noncompliant: Always false since 'a' is a number and 'b' a string
  // ...
}

```

#### Compliant solution

To address this issue, you can use the loose equality operator (`==`), which performs type coercion.

```

let a = 8;
let b = "8";

if (a == b) {
  // ...
}

```

Alternatively, use the strict equality operator (`===`) but ensure that the operands have the same type before performing the
comparison. You can explicitly convert the operands to a common type using functions like `Number()`, `String()`, or other
appropriate methods depending on the situation.

```

let a = 8;
let b = "8";

if (a === Number(b)) {
  // ...
}

```

## Introduction

This rule raises an issue when a strict equality operator is used to compare objects of different types.

## Resources

### Documentation

- 
MDN - [Strict equality (`===`)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_equality)

- 
MDN - [Strict inequality (`!==`)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_inequality)

- 
MDN - [Equality (`==`)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Equality)

- 
MDN - [Inequality (`!=`)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Inequality)

- 
MDN - [Type coercion](https://developer.mozilla.org/en-US/docs/Glossary/Type_coercion)

- 
MDN - [`Number()` constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/Number)

- 
MDN - [`String()` constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/String)

- 
MDN - [`Boolean()`
constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean/Boolean)
