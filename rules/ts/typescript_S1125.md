# Boolean literals should not be used in comparisons

**Key:** `typescript:S1125`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `clumsy`

## How To Fix

Remove redundant boolean literals from expressions to improve readability and make the code more maintainable.

```

if (someValue == true) { /* ... */ } // Noncompliant: Redundant comparison
if (someBooleanValue != true) { /* ... */ } // Noncompliant: Redundant comparison
if (booleanMethod() || false) { /* ... */ }  // Noncompliant: Redundant OR
doSomething(!false); // Noncompliant: Redundant negation

```

Remove redundant boolean literals to improve readability.

```

if (someValue) { /* ... */ }
if (!someBooleanValue) { /* ... */ }
if (booleanMethod()) { /* ... */ }
doSomething(true);

```

## Root Cause

A boolean literal can be represented in two different ways: `true` or `false`.
They can be combined with logical operators (`!, &&, ||, ==, !=`) to produce logical expressions that represent truth values.
However, comparing a boolean literal to a variable or expression that evaluates to a boolean value is unnecessary and can make the code harder to read
and understand.
The more complex a boolean expression is, the harder it will be for developers to understand its meaning and expected behavior, and it will favour the
introduction of new bugs.

## Resources

### Documentation

- 
MDN web docs - [Equality comparisons and
sameness](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Equality_comparisons_and_sameness)

- 
MDN web docs - [Boolean](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean)
