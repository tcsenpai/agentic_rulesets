# Cyclomatic Complexity of functions should not be too high

**Key:** `javascript:S1541`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** FOCUSED (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `brain-overload`

## Root Cause

The Cyclomatic Complexity of functions should not exceed a defined threshold. Complex code may perform poorly and can be difficult to test
thoroughly.

## Parameters

### `maximumFunctionComplexityThreshold`
The maximum authorized complexity in function
- **Type:** INTEGER
- **Default:** `10`
