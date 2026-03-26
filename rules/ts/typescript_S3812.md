# Parentheses should be used when negating "in" and "instanceof" operations

**Key:** `typescript:S3812`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

## Root Cause

Operator precedence determines the order in which different operators are evaluated when an expression contains multiple ones. It helps determine
how the expression is parsed and executed. JavaScript follows a specific set of rules to determine operator precedence.

Not being aware of JavaScript’s operator precedence rules can lead to unexpected and potentially incorrect results when evaluating
expressions. This is common when misapplying the logical negation operator (`!`). For instance, consider the difference between `!key
in dict` and `!(key in dict)`. The first looks for a boolean value (`!key`) in `dict`, and the other looks for
a string and inverts the result. The same applies for `!obj instanceof SomeClass`.

This rule raises an issue when the left operand of an `in` or `instanceof` operator is negated with `!`.

```

if (!"prop" in myObj) { // Noncompliant: checks whether !"prop", that is, false is in myObj
  doTheThing(); // this block is never executed
}

if (!foo instanceof MyClass) { // Noncompliant: "!foo" returns a boolean, which is not an instance of anything
  doTheOtherThing(); // this block is never executed either
}

```

You should use parentheses to force the order of evaluation of expressions mixing negation and `in` or `instanceof`
operators.

```

if (!("prop" in myObj)) {
  doTheThing();
}

if (!(foo instanceof MyClass)) {
  doTheOtherThing();
}

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-unsafe-negation](https://eslint.org/docs/latest/rules/no-unsafe-negation)

- 
MDN web docs - [Operator precedence](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Operator_precedence)

- 
MDN web docs - [Operator precedence
table](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Operator_precedence#table)

- 
MDN web docs - [Logical NOT (`!`)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_NOT)

- 
MDN web docs - [`instanceof`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/instanceof)

- 
MDN web docs - [`in` operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/in)
