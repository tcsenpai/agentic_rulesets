# Files should not be too complex

**Key:** `python:FileComplexity`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** DEPRECATED
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `brain-overload`

## Introduction

This rule is deprecated, and will eventually be removed.

## Root Cause

Most of the time, a very complex file breaks the Single Responsibility Principle and should be re-factored into several different files.

## Parameters

### `maximumFileComplexityThreshold`
The maximum authorized complexity in file
- **Type:** INTEGER
- **Default:** `200`
