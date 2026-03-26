# Lines should not be too long

**Key:** `python:LineLength`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** FORMATTED (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `convention`

## Root Cause

Scrolling horizontally to see a full line of code lowers the code readability.

## Parameters

### `maximumLineLength`
The maximum authorized line length
- **Type:** INTEGER
- **Default:** `120`
