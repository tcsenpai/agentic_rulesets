# Use "RegExp.test()" instead of "String.match()" or "RegExp.exec()" when only checking for pattern existence

**Key:** `typescript:S7775`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `performance`

## Introduction

This rule raises an issue when `String.match()` or `RegExp.exec()` methods are used in boolean contexts where only the
existence of a match matters, not the actual match details.

## Root Cause

When you only need to check if a regular expression pattern exists in a string, using `String.match()` or `RegExp.exec()` is
inefficient. These methods create and return match objects or arrays containing detailed information about the matches, which requires additional
memory allocation and processing time.

The `RegExp.test()` method is specifically designed for boolean checks. It returns `true` if the pattern is found and
`false` otherwise, without creating any match objects. This makes it faster and more memory-efficient for simple existence checks.

Using the wrong method can impact performance, especially in loops or frequently executed code paths. It also makes the code less clear about its
intent - when you see `test()`, it’s immediately obvious that only a boolean result is needed.

### What is the potential impact?

Using `String.match()` or `RegExp.exec()` instead of `RegExp.test()` for boolean checks creates unnecessary
performance overhead through extra memory allocation and processing. In performance-critical code or loops, this can lead to measurable slowdowns and
increased memory usage.

### How to fix?

Replace `String.match()` calls with `RegExp.test()` when used in boolean contexts. Move the regular expression to the left
side and call `test()` with the string as an argument.

#### Non-compliant code example

```

if (string.match(/unicorn/)) {
  // do something
} // Noncompliant

```

#### Compliant code example

```

if (/unicorn/.test(string)) {
  // do something
}

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [prefer-regexp-test](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/prefer-regexp-test.md)

- 
MDN: RegExp.prototype.test() - [Official
documentation for the RegExp test() method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/test)

- 
MDN: String.prototype.match() - [Official
documentation for the String match() method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/match)

- 
MDN: RegExp.prototype.exec() - [Official
documentation for the RegExp exec() method](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/exec)
