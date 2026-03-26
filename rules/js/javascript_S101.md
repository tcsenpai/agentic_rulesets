# Class names should comply with a naming convention

**Key:** `javascript:S101`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** IDENTIFIABLE (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `convention`

## Root Cause

Shared naming conventions allow teams to collaborate efficiently.

This rule raises an issue when a class name (or an interface for TypeScript) does not match a provided regular expression.

For example, with the default provided regular expression `^[A-Z][a-zA-Z0-9]*$`, the class:

```

class my_class {...} // Noncompliant

```

should be renamed to

```

class MyClass {...}

```

## Parameters

### `format`
Regular expression used to check the class names against.
- **Type:** STRING
- **Default:** `^\$?[A-Z][a-zA-Z0-9]*$`
