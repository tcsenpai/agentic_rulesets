# "\" should only be used as an escape character outside of raw strings

**Key:** `python:S1717`
**Type:** BUG
**Severity:** MAJOR
**Status:** DEPRECATED
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `deprecated`

## Introduction

This rule is deprecated, and will eventually be removed.

## Root Cause

Typically, backslashes are seen only as part of escape sequences. Therefore, the use of a backslash outside of a raw string or escape sequence
looks suspiciously like a broken escape sequence.

Characters recognized as escape-able are: `abfnrtvox\'"`

### Noncompliant code example

```

s = "Hello \world."
t = "Nice to \ meet you"
u = "Let's have \ lunch"

```

### Compliant solution

```

s = "Hello world."
t = "Nice to \\ meet you"
u = r"Let's have \ lunch"  // raw string

```
