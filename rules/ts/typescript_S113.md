# Files should end with a newline

**Key:** `typescript:S113`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** DEPRECATED
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

## Introduction

This rule is deprecated, and will eventually be removed.

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [eol-last](https://eslint.org/docs/latest/rules/eol-last)

## Root Cause

Some tools work better when files end with a newline.

This rule simply generates an issue if it is missing.

For example, a Git diff looks like this if the empty line is missing at the end of the file:

```

+class Test {
+}
\ No newline at end of file

```
