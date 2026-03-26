# Array methods ".map().flat()" should be replaced with ".flatMap()"

**Key:** `typescript:S7752`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `es2019`, `performance`

## Introduction

This rule raises an issue when `Array.prototype.map()` is immediately followed by `Array.prototype.flat()` with no arguments
or a depth of 1.

## Root Cause

JavaScript’s `Array.prototype.flatMap()` method combines the functionality of `map()` and `flat()` in a
single operation. When you chain `.map().flat()` or `.map().flat(1)`, you’re performing two separate operations that could
be done more efficiently and clearly with one.

The `flatMap()` method was specifically designed for this common pattern. It maps each element using a mapping function, then flattens
the result by one level. This approach has several advantages:

- 
**Better performance**: `flatMap()` avoids creating an intermediate array that `map()` would produce before
`flat()` processes it.

- 
**Clearer intent**: The method name explicitly communicates that you’re both mapping and flattening.

- 
**More concise**: One method call instead of two chained calls reduces code complexity.

- 
**Standard practice**: Using the dedicated method follows JavaScript best practices and makes code more maintainable.

The pattern `.map().flat()` is essentially reimplementing what `flatMap()` already does optimally.

### What is the potential impact?

Using `.map().flat()` instead of `.flatMap()` creates unnecessary intermediate arrays, which can impact memory usage and
performance, especially with large datasets. It also makes the code less readable and goes against JavaScript best practices.

### How to fix?

Replace the chained `.map().flat()` calls with a single `.flatMap()` call. The mapping function remains the same.

#### Non-compliant code example

```

const result = items.map(item => transform(item)).flat(); // Noncompliant

```

#### Compliant code example

```

const result = items.flatMap(item => transform(item));

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [prefer-array-flat-map](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/prefer-array-flat-map.md)

- 
MDN - Array.prototype.flatMap() - [Official
documentation for the flatMap() method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/flatMap)

- 
MDN - Array.prototype.flat() - [Official
documentation for the flat() method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/flat)

- 
MDN - Array.prototype.map() - [Official
documentation for the map() method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/map)
