# Literals should not be used as functions

**Key:** `javascript:S6958`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

## Root Cause

Calling a literal throws a TypeError, and is likely the result of an unintentional error in the code.

This rule raises an issue when an attempt is made to use a literal as a function.

```

true(); // Noncompliant, literal should not be used as function

```

This rule also detects when a literal is used as a *tag* function.

```

true``; // Noncompliant, literal should not be used as tag function

```

## Resources

### Documentation

- 
MDN web docs - [Functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions)

- 
MDN web docs - [Template literals](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals)
