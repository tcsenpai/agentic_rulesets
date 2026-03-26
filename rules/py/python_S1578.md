# Module names should comply with a naming convention

**Key:** `python:S1578`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** IDENTIFIABLE (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `convention`

## Root Cause

Shared coding conventions allow teams to collaborate effectively. For that reason, module names should conform to a defined standard.

## Parameters

### `format`
Regular expression used to check the module names against.
- **Type:** STRING
- **Default:** `(([a-z_][a-z0-9_]*)|([A-Z][a-zA-Z0-9]+))$`
