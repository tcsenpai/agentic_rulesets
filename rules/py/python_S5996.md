# Regex boundaries should not be used in a way that can never be matched

**Key:** `python:S5996`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

**Tags:** `regex`

## Root Cause

In regular expressions the boundaries `^` and `\A` can only match at the beginning of the input (or, in case of
`^` in combination with the `MULTILINE` flag, the beginning of the line) and `$`, `\Z` and `\z`
only at the end.

These patterns can be misused, by accidentally switching `^` and `$` for example, to create a pattern that can never
match.

### Noncompliant code example

```

# This can never match because $ and ^ have been switched around
r"$[a-z]+^" # Noncompliant

```

### Compliant solution

```

r"^[a-z]+$"

```
