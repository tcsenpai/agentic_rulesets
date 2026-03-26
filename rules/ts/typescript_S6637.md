# Unnecessary calls to ".bind()" should not be used

**Key:** `typescript:S6637`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

## Root Cause

The `.bind()` method allows specifying the value of `this` and, optionally, the values of some function arguments. However,
if `this` is not used in the function body, calls to `.bind()` do nothing and should be removed.

Calling `.bind()` on arrow functions is a bug because the value of `this` does not change when `.bind()` is
applied to arrow functions.

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-extra-bind](https://eslint.org/docs/latest/rules/no-extra-bind)

- 
MDN web docs - [`Function.prototype.bind()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_objects/Function/bind)

## How To Fix

Remove calls to `.bind()` method.

#### Noncompliant code example

```

let x = function fn() {
    return 123;
}.bind({value: 456}); // Noncompliant

let y = (() => this.body).bind(document); // Noncompliant

```

#### Compliant solution

```

let x = (function callback() {
    return this.body;
}).bind(document); // ok, not an arrow function

let y = (function print(x) {
    console.log(x);
}).bind(this, foo); // ok, binds argument

```

## Introduction

Unnecessary calls to `.bind()` should not be used.
