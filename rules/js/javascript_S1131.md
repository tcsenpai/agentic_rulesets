# Lines should not end with trailing whitespaces

**Key:** `javascript:S1131`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** DEPRECATED
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** FORMATTED (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

## Root Cause

Trailing whitespaces bring no information, they may generate noise when comparing different versions of the same file, and they can create bugs
when they appear after a `\` marking a line continuation. They should be systematically removed.

An automated code formatter allows to completely avoid this family of issues and should be used wherever possible.

```

// The following string will error if there is a whitespace after '\'
var str = "Hello \
World";

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-trailing-spaces](https://eslint.org/docs/latest/rules/no-trailing-spaces)

## Introduction

This rule is deprecated, and will eventually be removed.
