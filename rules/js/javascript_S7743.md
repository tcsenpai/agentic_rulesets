# Immediately invoked arrow functions with parenthesized expressions should be avoided

**Key:** `javascript:S7743`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `arrow-function`, `iife`

## Root Cause

Immediately Invoked Function Expressions (IIFEs) that use arrow functions with parenthesized expression bodies create unnecessarily complex and
hard-to-read code.

When you combine an arrow function’s concise syntax with parentheses around the expression body and immediate invocation, the result is
visually dense and difficult to parse. The multiple layers of parentheses make it challenging to distinguish between the function parameters, the
expression body, and the invocation arguments.

This pattern often indicates that the code would be clearer if broken down into separate steps or refactored into a named function. The immediate
invocation suggests the logic might be better expressed as sequential statements or extracted into a reusable function.

### What is the potential impact?

This issue primarily affects code maintainability and readability. Complex IIFE patterns can slow down development, make debugging more difficult,
and increase the likelihood of introducing bugs during code modifications. While not a security or performance concern, poor readability can lead to
misunderstandings and errors in code reviews and maintenance.

### How to fix?

Break down the IIFE into separate, clear statements. This makes the logic more explicit and easier to follow.

#### Non-compliant code example

```

const foo = (bar => (bar ? bar.baz : baz))(getBar()); // Noncompliant

```

#### Compliant code example

```

const bar = getBar();
const foo = bar ? bar.baz : baz;

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [no-unreadable-iife](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/no-unreadable-iife.md)

- 
MDN - Immediately Invoked Function Expression - [Comprehensive guide to IIFE patterns
and their usage](https://developer.mozilla.org/en-US/docs/Glossary/IIFE)

- 
MDN - Arrow Functions - [Complete reference for
arrow function syntax and behavior](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Arrow_functions)

## Introduction

This rule raises an issue when an arrow function with a parenthesized expression body is immediately invoked.
