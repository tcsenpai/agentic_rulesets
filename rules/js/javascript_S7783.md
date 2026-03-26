# "trimLeft()" and "trimRight()" should be replaced with "trimStart()" and "trimEnd()"

**Key:** `javascript:S7783`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `deprecated`, `es2019`

## Root Cause

The `trimLeft()` and `trimRight()` methods are deprecated aliases for `trimStart()` and `trimEnd()`.
While they still work, they exist only for backward compatibility and may be removed in future JavaScript versions.

The newer method names are preferred because:

- 
They follow the official ECMAScript specification

- 
They use direction-independent terminology, which is better for internationalization

- 
They improve code consistency across projects

- 
They future-proof your code against potential deprecation

Using deprecated methods can make your code appear outdated and may cause issues if these aliases are eventually removed from JavaScript
engines.

### What is the potential impact?

Using deprecated methods may lead to maintenance issues if the aliases are removed in future JavaScript versions. While the immediate impact is
minimal, it can affect code consistency and maintainability.

### How to fix?

Replace `trimLeft()` with `trimStart()` and `trimRight()` with `trimEnd()`. These methods have
identical functionality.

#### Non-compliant code example

```

const text = '  hello world  ';
const leftTrimmed = text.trimLeft(); // Noncompliant
const rightTrimmed = text.trimRight(); // Noncompliant

```

#### Compliant code example

```

const text = '  hello world  ';
const leftTrimmed = text.trimStart();
const rightTrimmed = text.trimEnd();

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [prefer-string-trim-start-end](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/prefer-string-trim-start-end.md)

- 
MDN: String.prototype.trimStart() - [Official documentation for the trimStart()
method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/trimStart)

- 
MDN: String.prototype.trimEnd() - [Official
documentation for the trimEnd() method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/trimEnd)

- 
MDN: String.prototype.trimLeft() - [Documentation showing trimLeft() as deprecated
alias](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/trimLeft)

- 
MDN: String.prototype.trimRight() - [Documentation showing trimRight() as
deprecated alias](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/trimRight)

## Introduction

This rule raises an issue when `trimLeft()` or `trimRight()` methods are used on strings.
