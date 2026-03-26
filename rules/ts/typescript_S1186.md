# Functions should not be empty

**Key:** `typescript:S1186`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `suspicious`

## Root Cause

An empty method is generally considered bad practice and can lead to confusion, readability, and maintenance issues.
Empty methods bring no functionality and are misleading to others as they might think the method implementation fulfills a specific and identified
requirement.

There are several reasons for a method not to have a body:

- 
It is an unintentional omission, and should be fixed to prevent an unexpected behavior in production.

- 
It is not yet, or never will be, supported. In this case an exception should be thrown.

- 
The method is an intentionally-blank override. In this case a nested comment should explain the reason for the blank override.

### Exceptions

This does not raise an issue in the following cases:

- 
Arrow functions as they can denote default values.

- 
Functions with a name starting with the prefix `on` like `onClick`.

- 
Functions whose name includes `noop`.

- 
Constructors as it is already covered by [S6647](/organizations/kynesyslabs/rules?open=javascript%3AS6647&rule_key=javascript%3AS6647).

```

static defaultProps = {
  listStyle: () => {}
};

function onClick() {
}

function myNoopFunction() {
}

class C {
  constructor() {}
}

```

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-empty-function](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-empty-function.mdx)

- 
MDN web docs - [Functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions)

### Related rules

- 
[S6647](/organizations/kynesyslabs/rules?open=javascript%3AS6647&rule_key=javascript%3AS6647) - Unnecessary constructors should be removed

## How To Fix

#### Noncompliant code example

```

function shouldNotBeEmpty() {  // Noncompliant - method is empty
}

function notImplemented() {  // Noncompliant - method is empty
}

function emptyOnPurpose() {  // Noncompliant - method is empty
}

```

#### Compliant solution

```

function shouldNotBeEmpty() {
  doSomething();
}

function notImplemented() {
  throw new Error("notImplemented() cannot be performed because ...");
}

function emptyOnPurpose() {
  // comment explaining why the method is empty
}

```
