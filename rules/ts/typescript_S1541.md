# Cyclomatic Complexity of functions should not be too high

**Key:** `typescript:S1541`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** FOCUSED (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `brain-overload`

## Root Cause

The Cyclomatic Complexity of functions should not exceed a defined threshold. Complex code may perform poorly and can be difficult to test
thoroughly.

## Parameters

### `Threshold`
The maximum authorized complexity.
- **Type:** INTEGER
- **Default:** `10`
