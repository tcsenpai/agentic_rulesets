# Quotes for string literals should be used consistently

**Key:** `typescript:S1441`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** DEPRECATED
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** FORMATTED (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

## Root Cause

This rule checks that all string literals use the same kind of quotes.

### Noncompliant code example

Using the parameter default (forcing single quotes):

```

var firstParameter = "something"; // Noncompliant

```

### Compliant solution

```

var firstParameter = 'something';

```

### Exceptions

Strings that contain quotes are ignored.

```

let heSaid = "Then he said 'What?'."  // ignored
let sheSaid = '"Whatever!" she replied.'  // ignored

```

## Introduction

This rule is deprecated, and will eventually be removed.

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [quotes](https://eslint.org/docs/latest/rules/quotes)

## Parameters

### `singleQuotes`
Set to true to require single quotes, false for double quotes.
- **Type:** STRING
- **Default:** `single`
