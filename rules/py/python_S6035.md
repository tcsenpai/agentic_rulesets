# Single-character alternations in regular expressions should be replaced with character classes

**Key:** `python:S6035`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `regex`

## Root Cause

When an alternation contains multiple alternatives that consist of a single character, it can be rewritten as a character class. This should be
preferred because it is more efficient.

### Noncompliant code example

```

r"a|b|c" # Noncompliant

```

### Compliant solution

```

r"[abc]"
# or
r"[a-c]"

```
