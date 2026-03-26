# Walrus operator should not make code confusing

**Key:** `python:S5685`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `bad-practice`, `confusing`, `pep`

## Root Cause

The [walrus operator](https://www.python.org/dev/peps/pep-0572) `:=` (also known as "assignment expression") should be used
with caution as it can easily make code more difficult to understand and thus maintain. In such case it is advised to refactor the code and use an
assignment statement (i.e. `=`) instead.

Reasons why it is better to avoid using the walrus operator in Python:

  - **Readability:** The walrus operator can lead to more complex and nested expressions, which might reduce the readability of the
  code, especially for developers who are not familiar with this feature.

  - **Compatibility:** If you are working on projects that need to be compatible with older versions of Python (before 3.8), you should
  avoid using the walrus operator, as it won’t be available in those versions.

## Introduction

This rule raises an issue when the walrus operator is used in a way which makes the code confusing, as described in [PEP 572](https://www.python.org/dev/peps/pep-0572/#exceptional-cases).

## Resources

### Documentation

  - Python Documentation - [PEP 572 – Assignment Expressions](https://www.python.org/dev/peps/pep-0572)

  - Python Documentation - [PEP 572 - Assignment Expressions - Exceptional
  cases](https://www.python.org/dev/peps/pep-0572/#exceptional-cases)

## How To Fix

Avoid using the walrus operator for the cases when it is not mandatory.

#### Noncompliant code example

```

v0 = (v1 := f(p))  # Noncompliant: Use an assignment statement ("=") instead; ":=" operator is confusing in this context
f'{(x:=10)}' # Noncompliant: Move this assignment out of the f-string; ":=" operator is confusing in this context

```

#### Compliant solution

```

v0 = v1 = f(p)
x = 10
f'{x}'

```
