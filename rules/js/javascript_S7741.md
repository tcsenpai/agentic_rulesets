# "typeof" should not be used to check for "undefined"

**Key:** `javascript:S7741`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `readability`, `style`

## Introduction

This rule raises an issue when code uses `typeof variable === 'undefined'` or `typeof variable !== 'undefined'` to check if a
value is undefined.

## Root Cause

Using `typeof` to check for `undefined` values is unnecessarily verbose and makes code harder to read. The pattern
`typeof value === 'undefined'` was historically necessary in older JavaScript versions (pre-ES5) because the global `undefined`
could be reassigned. However, this is no longer a concern in modern JavaScript environments.

The `typeof` operator returns a string, which means you’re comparing strings rather than directly checking the value. This adds an
extra layer of complexity that serves no purpose in most cases. Direct comparison with `undefined` is more straightforward and
expressive.

The only legitimate use case for `typeof` when checking undefined is when you need to verify if a global variable exists without
throwing a ReferenceError. However, even in this case, using `globalThis.variableName === undefined` is often a clearer alternative.

### What is the potential impact?

This issue primarily affects code readability and maintainability. While it doesn’t introduce security vulnerabilities or runtime errors, it
makes the codebase more verbose and harder to understand. Developers may spend extra time parsing the intent of `typeof` checks when a
simple comparison would be clearer.

### How to fix?

Replace `typeof` checks with direct comparison to `undefined`. This makes the code more concise and easier to read.

#### Non-compliant code example

```

function processValue(value) {
  if (typeof value === 'undefined') { // Noncompliant
    return 'No value provided';
  }
  return value;
}

```

#### Compliant code example

```

function processValue(value) {
  if (value === undefined) {
    return 'No value provided';
  }
  return value;
}

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [no-typeof-undefined](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/no-typeof-undefined.md)

- 
MDN - typeof operator - [Documentation about the typeof
operator and its use cases](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof)

- 
MDN - undefined - [Documentation about the
undefined primitive value](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/undefined)

- 
MDN - globalThis - [Documentation about
globalThis for accessing global variables safely](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/globalThis)
