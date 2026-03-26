# Use "globalThis" instead of "window", "self", or "global"

**Key:** `javascript:S7764`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `es2020`, `portability`

## Root Cause

`globalThis` is the standardized way to access the global object across all JavaScript environments. Before `globalThis`,
developers had to use different global references depending on the environment:

- 
`window` in browsers

- 
`global` in Node.js

- 
`self` in Web Workers

This created compatibility issues when code needed to run in multiple environments. Using environment-specific globals makes code less portable and
harder to maintain.

`globalThis` was introduced in ES2020 as a unified solution that works consistently across all JavaScript environments. It provides the
same global object reference regardless of whether your code runs in a browser, Node.js, or Web Worker.

Using `globalThis` makes your code more future-proof and eliminates the need for environment detection when accessing global
properties.

### What is the potential impact?

Using environment-specific global references reduces code portability and can cause runtime errors when code is moved between different JavaScript
environments. This makes applications harder to maintain and test across different platforms.

### How to fix?

Replace `window` with `globalThis` when accessing global properties or the global object itself.

#### Non-compliant code example

```

const config = window.APP_CONFIG; // Noncompliant
window.myGlobalVar = 'value'; // Noncompliant

```

#### Compliant code example

```

const config = globalThis.APP_CONFIG;
globalThis.myGlobalVar = 'value';

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [prefer-global-this](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/prefer-global-this.md)

- 
MDN - globalThis - [Complete documentation for
the globalThis global property](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/globalThis)

- 
ECMAScript 2020 globalThis proposal - [The original TC39 proposal that introduced globalThis](https://github.com/tc39/proposal-global)

### Standards

- 
ECMAScript 2020 (ES11) - [ECMAScript specification for globalThis](https://262.ecma-international.org/11.0/#sec-globalthis)

## Introduction

This rule raises an issue when code uses `window`, `self`, or `global` to access the global object, except for
environment-specific APIs and events.
