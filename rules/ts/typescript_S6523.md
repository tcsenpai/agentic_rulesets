# Optional chaining should not be used if returning "undefined" throws an error

**Key:** `typescript:S6523`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `bad-practice`, `es2020`

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-unsafe-optional-chaining](https://eslint.org/docs/latest/rules/no-unsafe-optional-chaining)

- 
MDN web docs - [Optional chaining (?.)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Optional_chaining)

- 
MDN web docs - [Nullish coalescing operator
(??)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Nullish_coalescing)

- 
MDN web docs - [Logical OR (||)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR)

- 
MDN web docs - [Conditional (ternary)
operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_operator)

## Root Cause

The optional chaining operator `?.` allows to access a deeply nested property, returning `undefined` if the property or any
intermediate object is `undefined`.

This usually means that the expression is expected to evaluate as `undefined` in some cases. Therefore, using the optional chaining
operator in a context where returning `undefined` throws an error can lead to runtime exceptions.

```

(event?.callback)(); // Noncompliant: when 'event' does not have 'callback' property TypeError is thrown
const { code } = event?.error; // Noncompliant: when 'event' does not have 'error' property TypeError is thrown
func(...event?.values); // Noncompliant: when 'event' does not have 'values' property TypeError is thrown

```

Since optional chaining represents multiple execution branches, having an error thrown in such a context can be hard to debug.

## How To Fix

In order to prevent runtime errors, you should provide fallbacks for when the optional chaining operator short-circuits to
`undefined`.

- 
Nullish coalescing operator `??`

```

(event?.callback ?? defaultCallback)();

```

- 
Logical OR operator `||`

```

(event?.callback || defaultCallback)();

```

- 
Ternary operator `condition ? exprIfTrue : exprIfFalse`

```

(event?.callback ? event?.callback : defaultCallback)();

```
