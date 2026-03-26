# Non-null assertions should not be used misleadingly

**Key:** `typescript:S6568`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `clumsy`, `confusing`

## How To Fix

If you really meant to use the non-null assertion on the variable on which the issue is raised, you can simply move the non-null assertion to
another expression, or define a new one.
Otherwise, if an extra whitespace slipped in the middle of a negative comparator, you can simply remove it.

#### Noncompliant code example

```

let foo: number | undefined;
foo = bar! = 12; // Noncompliant; Is that really what's meant?
if (foo! == bar) { // Noncompliant; Is that really what's meant?
  // ...
}
if (foo! === bar) { // Noncompliant; Is that really what's meant?
  // ...
}

```

#### Compliant solution

```

let foo: number | undefined;
foo = bar = 12;
if (foo == bar) {
  // ...
}
if (foo === bar) {
  // ...
}

```

## Introduction

The usage of non-null assertion in front of assignments or comparators (`! =`, `! ==` or `! ===`) can be too
easily confused with a negative comparison.

The rule raises an issue when `! =`, `! ==` and `! ===` are used with a whitespace between the two operators.

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-confusing-non-null-assertion](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-confusing-non-null-assertion.mdx)

- 
TypeScript Documentation - [Non-null
Assertion Operator (Postfix `!`)](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#non-null-assertion-operator-postfix-)

## Root Cause

The usage of non-null assertion on the left-hand side of an assignment or comparison can be misread and produce unexpected results when one would
expect a negative comparator.
