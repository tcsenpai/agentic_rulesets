# Unnecessary imports should be removed

**Key:** `python:S1128`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `convention`, `unused`

## Root Cause

Importing names and not using them can be a source of confusion and lead to maintainability issues.

Such imports should be removed.

### Noncompliant code example

```

from mymodule import foo, bar, qix  # Noncompliant: bar is unused

foo()
qix()

```

### Compliant solution

```

from mymodule import foo, qix

foo()
qix()

```

## Introduction

This rule raises an issue when an imported name is unused.
