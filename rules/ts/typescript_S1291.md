# Track uses of "NOSONAR" comments

**Key:** `typescript:S1291`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `bad-practice`

## Root Cause

Any issue to quality rule can be deactivated with the `NOSONAR` marker. This marker is pretty useful to exclude false-positive results
but it can also be used abusively to hide real quality flaws.

This rule raises an issue when `NOSONAR` is used.
