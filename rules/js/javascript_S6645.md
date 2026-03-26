# Variables should not be initialized to undefined

**Key:** `javascript:S6645`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-undef-init](https://eslint.org/docs/latest/rules/no-undef-init)

- 
MDN web docs - [`undefined`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/undefined)

- 
MDN web docs - [`let`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let)

- 
MDN web docs - [`var`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/var)

- 
MDN web docs - [hoisting](https://developer.mozilla.org/en-US/docs/Glossary/Hoisting)

## Root Cause

Initializing a variable to `undefined` is unnecessary and should be avoided. A variable will automatically be set to
`undefined` if you declare it without initialization, so the initialization code is redundant in this case.

```

var foo = undefined; // Noncompliant: replace with var foo;
let bar = undefined; // Noncompliant: replace with let foo;

```
