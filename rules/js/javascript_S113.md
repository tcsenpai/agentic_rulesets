# Files should end with a newline

**Key:** `javascript:S113`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** DEPRECATED
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

## Root Cause

Some tools work better when files end with a newline.

This rule simply generates an issue if it is missing.

For example, a Git diff looks like this if the empty line is missing at the end of the file:

```

+class Test {
+}
\ No newline at end of file

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [eol-last](https://eslint.org/docs/latest/rules/eol-last)

## Introduction

This rule is deprecated, and will eventually be removed.
