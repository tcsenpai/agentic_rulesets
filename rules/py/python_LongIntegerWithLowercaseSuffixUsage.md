# Long suffix "L" should be upper case

**Key:** `python:LongIntegerWithLowercaseSuffixUsage`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `convention`

## Root Cause

The long suffix should always be written in uppercase, i.e. 'L', as the lowercase 'l' can easily be confused with the digit one '1'.

### Noncompliant code example

```

return 10l  // Noncompliant; easily confused with one zero one

```

### Compliant solution

```

return 10L

```
