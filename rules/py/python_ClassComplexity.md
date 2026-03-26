# Cyclomatic Complexity of classes should not be too high

**Key:** `python:ClassComplexity`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** DEPRECATED
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `brain-overload`

## Introduction

This rule is deprecated, and will eventually be removed.

## Root Cause

The cyclomatic complexity of a class should not exceed a defined threshold. Complex code can perform poorly and will in any case be difficult to
understand and therefore to maintain.

## Parameters

### `maximumClassComplexityThreshold`
Maximum complexity allowed
- **Type:** INTEGER
- **Default:** `200`
