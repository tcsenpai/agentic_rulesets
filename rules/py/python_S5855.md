# Regex alternatives should not be redundant

**Key:** `python:S5855`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `regex`

## Introduction

This rule raises an issue when multiple branches of a regex alternative match the same input.

## Root Cause

If an alternative in a regular expression only matches things that are already matched by another alternative, that alternative is redundant and
serves no purpose.

In the best case this means that the offending subpattern is merely redundant and should be removed. In the worst case it’s a sign that this regex
does not match what it was intended to match and should be reworked.

#### Noncompliant code example

```

r"[ab]|a"   # Noncompliant: the "|a" is redundant because "[ab]" already matches "a"
r".*|a"     # Noncompliant: .* matches everything, so any other alternative is redundant

```

#### Compliant solution

```

r"[ab]"
r".*"

```
