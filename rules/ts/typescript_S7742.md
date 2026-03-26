# Polyfills should not be used when native support is available in target environments

**Key:** `typescript:S7742`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `bundle-size`, `performance`, `polyfill`

## Root Cause

Polyfills are JavaScript libraries that provide modern functionality to older environments that don’t support it natively. While polyfills
are essential for supporting legacy browsers or older Node.js versions, they become unnecessary overhead when all your target environments already
support the feature natively.

Using unnecessary polyfills creates several problems:

- 
**Increased bundle size**: Polyfills add extra code to your application, making it larger and slower to download

- 
**Performance overhead**: Polyfill implementations are often slower than native browser implementations

- 
**Maintenance burden**: Extra dependencies require updates and security monitoring

- 
**Runtime complexity**: Polyfills may behave slightly differently from native implementations

Modern build tools and package managers make it easy to accidentally include polyfills even when they’re not needed. This often happens
when:

- 
Target environments are updated but polyfill dependencies remain

- 
Developers copy code from projects with different browser support requirements

- 
Automatic polyfill injection tools are overly conservative

By removing unnecessary polyfills, you can reduce your application’s size, improve performance, and simplify your dependency tree while
maintaining the same functionality.

### What is the potential impact?

Using unnecessary polyfills increases bundle size and reduces application performance. In large applications, this can significantly impact load
times and user experience, especially on slower networks or devices.

### How to fix?

Remove the polyfill import and use the native method directly. The native implementation will be available in all your target environments.

#### Non-compliant code example

```

import assign from 'object-assign';

const result = assign({}, obj1, obj2); // Noncompliant

```

#### Compliant code example

```

// No import needed - Object.assign is natively supported
const result = Object.assign({}, obj1, obj2);

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [no-unnecessary-polyfills](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/no-unnecessary-polyfills.md)

- 
core-js-compat - [Tool for checking JavaScript feature compatibility
across different environments](https://github.com/zloirock/core-js/tree/HEAD/packages/core-js-compat)

- 
Browserslist - [Tool for specifying target browser versions for your project](https://browsersl.ist/)

- 
MDN Web Docs - Polyfill - [Explanation of what polyfills are and when to use
them](https://developer.mozilla.org/en-US/docs/Glossary/Polyfill)

## Introduction

This rule raises an issue when code imports a polyfill for a feature that is already natively supported by all specified target environments.
