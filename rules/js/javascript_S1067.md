# Expressions should not be too complex

**Key:** `javascript:S1067`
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

The complexity of an expression is defined by the number of `&&`, `||` and `condition ? ifTrue : ifFalse`
operators it contains.

A single expression’s complexity should not become too high to keep the code readable.

## Parameters

### `max`
Maximum number of allowed conditional operators in an expression
- **Type:** INTEGER
- **Default:** `3`
