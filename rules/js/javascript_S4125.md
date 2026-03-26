# "typeof" expressions should only be compared to valid values

**Key:** `javascript:S4125`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [valid-typeof](https://eslint.org/docs/latest/rules/valid-typeof)

- 
MDN web docs - [typeof](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof)

- 
MDN web docs - [Primitive values](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Data_structures#primitive_values)

## Root Cause

The `typeof` operator returns a string indicating the type of its argument, and the set of returned values is limited:

- 
`"undefined"`

- 
`"boolean"`

- 
`"number"`

- 
`"string"`

- 
`"symbol"` (since ECMAScript 2015)

- 
`"function"`

- 
`"object"` (for `null` and any other object)

- 
`"bigint"` (since ECMAScript 2020)

Compare a `typeof` expression to anything else, and the result will always be `false`.

```

function isNumber(x) {
  return typeof x === "Number"; // Noncompliant: the function always returns 'false'
}

```

Instead, make sure you are always comparing the expression against one of the seven possible values.

```

function isNumber(x) {
  return typeof x === "number";
}

```
