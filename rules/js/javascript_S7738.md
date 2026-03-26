# Single-element arrays should not be passed to Promise methods

**Key:** `javascript:S7738`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `confusing`, `javascript`

## Root Cause

Passing single-element arrays to Promise methods like `Promise.all()`, `Promise.any()`, or `Promise.race()` is
usually a mistake that adds unnecessary complexity.

These methods are designed to handle multiple asynchronous operations concurrently. When you pass a single-element array, you’re not taking
advantage of their core functionality - coordinating multiple promises.

For example, `Promise.all([singlePromise])` does the same thing as just awaiting `singlePromise` directly, but with extra
overhead and less readable code. The array wrapper serves no purpose and can confuse other developers about your intentions.

This pattern often appears when:

- 
Code originally handled multiple promises but was later simplified

- 
Developers misunderstand how Promise methods work

- 
Copy-paste errors introduce unnecessary array wrapping

Using the promise directly makes your code cleaner, more performant, and clearer about your actual intent.

### What is the potential impact?

This issue reduces code readability and adds unnecessary complexity. While it doesn’t cause runtime errors, it can confuse other developers
and indicates a misunderstanding of Promise APIs. The extra array allocation and method call also create minor performance overhead.

### How to fix?

Remove the array wrapper and await the promise directly. This is cleaner and more efficient than using Promise methods with single elements.

#### Non-compliant code example

```

const result = await Promise.all([promise]); // Noncompliant

```

#### Compliant code example

```

const result = await promise;

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [no-single-promise-in-promise-methods](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/no-single-promise-in-promise-methods.md)

- 
MDN - Promise.all() - [Documentation for
Promise.all() method and its proper usage](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/all)

- 
MDN - Promise.race() - [Documentation for
Promise.race() method and when to use it](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/race)

- 
MDN - Promise.any() - [Documentation for
Promise.any() method and its use cases](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/any)

## Introduction

This rule raises an issue when `Promise.all()`, `Promise.any()`, or `Promise.race()` is called with an array
containing exactly one element.
