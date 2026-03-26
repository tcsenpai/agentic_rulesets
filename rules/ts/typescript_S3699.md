# The return value of void functions should not be used

**Key:** `typescript:S3699`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

## Resources

### Documentation

- 
MDN web docs - [`undefined` global
property](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/undefined)

- 
MDN web docs - [`return` statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/return)

## Introduction

This rule raises an issue when a function call result is used, even though the function does not return anything.

## Root Cause

When a function in JavaScript does not have a return statement or if it has a return statement without a value, it implicitly returns
`undefined`. This means that a function without a return statement or with an empty return statement is, in a way, a "void" function, as it
doesn’t return any specific value.

Therefore, attempting to use the return value of a void function in JavaScript is meaningless, and it can lead to unexpected behavior or
errors.

#### Noncompliant code example

```

function foo() {
  console.log("Hello, World!");
}

let a = foo(); // Noncompliant: Assigning the return value of a void function

```

You should not use in any way the return value of a void function.

#### Compliant solution

```

function foo() {
  console.log("Hello, World!");
}

foo();

```
