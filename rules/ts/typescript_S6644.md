# Ternary operator should not be used instead of simpler alternatives

**Key:** `typescript:S6644`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

## Root Cause

Ternary operator should not be used to select between two boolean values, or instead of a logical `OR` operation. Ternary expressions
are often difficult to read, so if a simpler syntax exists, it should be used instead of a ternary expression. This happens when

- 
the expression returns two boolean values

```

let isGood = value > 0 ? true : false; // Non-compliant, replace with value > 0
let isBad = value > 0 ? false : true; // Non-compliant, replace with !(value > 0)

```

- 
the same value is used for both the conditional test and the consequent

```

let a = x ? x : y;  // Non-compliant, replace with x || y

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-unneeded-ternary](https://eslint.org/docs/latest/rules/no-unneeded-ternary)

- 
MDN web docs - [Ternary operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_operator)

- 
MDN web docs - [Logical NOT (!)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_NOT)

- 
MDN web docs - [Logical OR (||)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR)
