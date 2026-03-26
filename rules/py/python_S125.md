# Sections of code should not be commented out

**Key:** `python:S125`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `unused`

## Root Cause

Commented-out code distracts the focus from the actual executed code. It creates a noise that increases maintenance code. And because it is never
executed, it quickly becomes out of date and invalid.

Commented-out code should be deleted and can be retrieved from source control history if required.

## Parameters

### `exception`
Regular expression used to ignore commented out code. Only a full match is excluded.
- **Type:** STRING
- **Default:** `(fmt|py\w+):.*`
