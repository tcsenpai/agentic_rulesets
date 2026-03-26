# "switch" statements should not have too many "case" clauses

**Key:** `javascript:S1479`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** FOCUSED (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `brain-overload`

## Root Cause

When `switch` statements have large sets of `case` clauses, it is usually an attempt to map two sets of data. A real map
structure would be more readable and maintainable, and should be used instead.

## Parameters

### `maximum`
Maximum number of \"case\".
- **Type:** INTEGER
- **Default:** `30`
