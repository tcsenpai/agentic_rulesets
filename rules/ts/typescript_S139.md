# Comments should not be located at the end of lines of code

**Key:** `typescript:S139`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** DEPRECATED
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** FORMATTED (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [line-comment-position](https://eslint.org/docs/latest/rules/line-comment-position)

## Introduction

This rule is deprecated, and will eventually be removed.

## Root Cause

This rule verifies that single-line comments are not located at the ends of lines of code. The main idea behind this rule is that in order to be
really readable, trailing comments would have to be properly written and formatted (correct alignment, no interference with the visual structure of
the code, not too long to be visible) but most often, automatic code formatters would not handle this correctly: the code would end up less readable.
Comments are far better placed on the previous empty line of code, where they will always be visible and properly formatted.

### Noncompliant code example

```

var a1 = b + c; // This is a trailing comment that can be very very long

```

### Compliant solution

```

// This very long comment is better placed before the line of code
var a2 = b + c;

```

## Parameters

### `pattern`
Pattern (JavaScript syntax) for text of trailing comments that are allowed.
- **Type:** STRING
- **Default:** `^\s*[^\s]+$`
