# Extra semicolons should be removed

**Key:** `typescript:S1116`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** DEPRECATED
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

## Root Cause

Extra semicolons (`;`) are usually introduced by mistake, for example because:

- 
It was meant to be replaced by an actual statement, but this was forgotten.

- 
There was a typo which lead the semicolon to be doubled, i.e. `;;`.

- 
There was a misunderstanding about where semicolons are required or useful.

### Noncompliant code example

```

var x = 1;; // Noncompliant

function foo() {
};  // Noncompliant

```

### Compliant solution

```

var x = 1;

function foo() {
}

```

### Exceptions

This rule does not apply when the semicolon is after a line break and before `(` or `[` as it is often used in semicolon-less
style.

```

var hello = 'Hello'
var world = 'World!'
var helloWorld = hello + ' ' + world
;[...helloWorld].forEach(c => console.log(c))

```

```

var a = 1
var b = 2 * a
;(a + b).toString()

```

## Introduction

This rule is deprecated, and will eventually be removed.

## Resources

### Documentation

- 
[ESLint Stylistic](https://eslint.style/) - Rule [no-extra-semi](https://eslint.style/rules/no-extra-semi)
