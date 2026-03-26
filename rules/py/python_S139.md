# Comments should not be located at the end of lines of code

**Key:** `python:S139`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** FORMATTED (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `convention`

## Root Cause

This rule verifies that single-line comments are not located at the ends of lines of code. The main idea behind this rule is that in order to be
really readable, trailing comments would have to be properly written and formatted (correct alignment, no interference with the visual structure of
the code, not too long to be visible) but most often, automatic code formatters would not handle this correctly: the code would end up less readable.
Comments are far better placed on the previous empty line of code, where they will always be visible and properly formatted.

### Noncompliant code example

```

a = b + c   # This is a trailing comment that can be very very long

```

### Compliant solution

```

# This very long comment is better placed before the line of code
a = b + c

```

## Parameters

### `legalTrailingCommentPattern`
Pattern for text of trailing comments that are allowed. By default, Mypy and Black pragma comments as well as comments containing only one word.
- **Type:** STRING
- **Default:** `^#\s*+([^\s]++|fmt.*|type.*|noqa.*)$`
