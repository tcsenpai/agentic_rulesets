# Functions should not have too many lines of code

**Key:** `python:S138`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** FOCUSED (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `brain-overload`

## Root Cause

A function that grows too large tends to aggregate too many responsibilities.

Such functions inevitably become harder to understand and therefore harder to maintain.

Above a specific threshold, it is strongly advised to refactor into smaller functions which focus on well-defined tasks.

Those smaller functions will not only be easier to understand, but also probably easier to test.

## Parameters

### `max`
Maximum authorized lines of code in a function
- **Type:** INTEGER
- **Default:** `100`
