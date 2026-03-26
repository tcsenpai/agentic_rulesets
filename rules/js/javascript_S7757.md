# Class properties should be declared as fields rather than assigned in constructors

**Key:** `javascript:S7757`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `convention`, `es2022`

## Root Cause

Modern JavaScript supports class field declarations, which provide a cleaner and more readable way to define class properties compared to
constructor assignments.

When properties are assigned in constructors using `this.property = value`, the code becomes more verbose and harder to read. Class
field declarations offer several advantages:

- 
**Better readability**: Property declarations are immediately visible at the class level

- 
**Reduced boilerplate**: No need for constructor code when only setting default values

- 
**Consistent syntax**: Aligns with modern JavaScript standards and practices

- 
**Clearer intent**: Makes it obvious which properties belong to the class

Class field declarations also work with both public and private properties (using the `#` prefix), providing a unified approach to
property definition.

### What is the potential impact?

This issue affects code maintainability and readability. While it doesn’t cause runtime errors, using outdated patterns makes the codebase
harder to understand and maintain. Teams working with modern JavaScript expect to see class field syntax, and constructor-based assignments can appear
outdated or unnecessarily verbose.

### How to fix?

Move simple property assignments from the constructor to class field declarations. This makes the code more concise and follows modern JavaScript
conventions.

#### Non-compliant code example

```

class Foo {
  constructor() {
    this.foo = 'foo'; // Noncompliant
  }
}

```

#### Compliant code example

```

class Foo {
  foo = 'foo';
}

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [prefer-class-fields](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/prefer-class-fields.md)

- 
MDN - Public class fields - [Documentation on
public class field declarations in JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/Public_class_fields)

- 
MDN - Private class features - [Documentation
on private class fields and methods](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/Private_class_fields)

- 
ESLint - no-useless-constructor - [Complementary rule to remove empty
constructors after applying this fix](https://eslint.org/docs/latest/rules/no-useless-constructor)

## Introduction

This rule raises an issue when properties are assigned to `this` in a constructor instead of being declared as class fields.
