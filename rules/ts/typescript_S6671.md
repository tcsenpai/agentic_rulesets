# Literals should not be used for promise rejection

**Key:** `typescript:S6671`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `type-dependent`

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [prefer-promise-reject-errors](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/prefer-promise-reject-errors.mdx)

- 
MDN web docs - [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)

- 
MDN web docs - [Error](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)

### Related rules

- 
[S3696](/organizations/kynesyslabs/rules?open=javascript%3AS3696&rule_key=javascript%3AS3696) - Literals should not be thrown

## Root Cause

The use of literals (primitive values such as strings, numbers, booleans, etc.) for promise rejection is generally discouraged. While it is
syntactically valid to provide literals as a rejected promise value, it is considered best practice to use instances of the Error class or its
subclasses instead.

Using an instance of the Error class allows you to provide more meaningful information about the error. The Error class and its subclasses provide
properties such as message and stack that can be used to convey useful details about the error, such as a description of the problem, the context in
which it occurred, or a stack trace for debugging.

```

new Promise(function(resolve, reject) {
  reject(); // Noncompliant: use Error object to provide rejection reason
});

new Promise(function(resolve, reject) {
  reject('Something went wrong'); // Noncompliant: use Error object instead of literal
});

```

To fix your code provide an instance of the Error class to the promise reject function.

```

new Promise(function(resolve, reject) {
  reject(new Error('Network timeout'));
});

new Promise(function(resolve, reject) {
  reject(new Error('Something went wrong'));
});

```
