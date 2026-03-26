# Array length checks should not be used before "some()" and "every()" calls

**Key:** `javascript:S7745`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `confusing`

## Introduction

This is an issue when checking array length before calling `Array#some()` or `Array#every()` methods in cases where the
length check is redundant.

## Root Cause

JavaScript’s `Array#some()` and `Array#every()` methods already handle empty arrays correctly without requiring
explicit length checks.

The `Array#some()` method returns `false` when called on an empty array because no elements can satisfy the condition.
Similarly, `Array#every()` returns `true` for empty arrays following the principle of vacuous truth - if there are no elements,
then technically all elements satisfy the condition.

When developers add unnecessary length checks before these method calls, it creates redundant code that:

- 
Makes the code longer and harder to read

- 
Suggests a misunderstanding of how these array methods work

- 
Can confuse other developers about the actual behavior of the code

- 
Adds unnecessary complexity to logical expressions

The redundant patterns typically look like `array.length === 0 || array.every(…​)` or `array.length !== 0 &&
array.some(…​)`. In both cases, the length check doesn’t change the final result because the array methods already handle
empty arrays appropriately.

### What is the potential impact?

This issue primarily affects code readability and maintainability. While it doesn’t cause functional bugs, it can lead to confusion among
team members and makes the codebase unnecessarily verbose. Removing these redundant checks results in cleaner, more idiomatic JavaScript code that
better expresses the developer’s intent.

### How to fix?

Remove the redundant length check when using `Array#every()` with OR logic. The `every()` method already returns
`true` for empty arrays.

#### Non-compliant code example

```

if (array.length === 0 || array.every(Boolean)) { // Noncompliant
  // Handle case
}

```

#### Compliant code example

```

if (array.every(Boolean)) {
  // Handle case
}

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [no-useless-length-check](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/no-useless-length-check.md)

- 
MDN - Array.prototype.some() - [Official
documentation for the Array.some() method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/some)

- 
MDN - Array.prototype.every() - [Official
documentation for the Array.every() method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/every)
