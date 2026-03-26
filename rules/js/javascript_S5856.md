# Regular expressions should be syntactically valid

**Key:** `javascript:S5856`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

**Tags:** `type-dependent`

## Root Cause

Regular expressions have their own syntax that is understood by regular expression engines. Those engines will throw an exception at runtime if
they are given a regular expression that does not conform to that syntax.

To avoid syntax errors, special characters should be escaped with backslashes when they are intended to be matched literally and references to
capturing groups should use the correctly spelled name or number of the group.

To match a literal string, rather than a regular expression, either all special characters should be escaped or methods that don’t use
regular expressions should be used.

### Noncompliant code example

```

new RegExp("([");
str.match("([");

```

### Compliant solution

```

new RegExp("\\(\\[");
str.match("\\(\\[");
str.replace("([", "{");

```
