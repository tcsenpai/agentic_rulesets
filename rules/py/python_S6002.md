# Regex lookahead assertions should not be contradictory

**Key:** `python:S6002`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

**Tags:** `regex`

## Introduction

This rule raises an issue when a regex lookahead contradicts the rest of the regex.

## Root Cause

Lookahead assertions are a regex feature that makes it possible to look ahead in the input without consuming it. It is often used at the end of
regular expressions to make sure that substrings only match when they are followed by a specific pattern.

For example, the following pattern will match an "a" only if it is directly followed by a "b". This does not consume the "b" in the process:

```

r"a(?=b)"

```

However, lookaheads can also be used in the middle (or at the beginning) of a regex. In that case there is the possibility that what comes after
the lookahead contradicts the pattern inside the lookahead. Since the lookahead does not consume input, this makes the lookahead impossible to match
and is a sign that there’s a mistake in the regular expression that should be fixed.

#### Noncompliant code example

```

r"(?=a)b" # Noncompliant, the same character can't be equal to 'a' and 'b' at the same time

```

#### Compliant solution

```

r"(?<=a)b"
r"a(?=b)"

```
