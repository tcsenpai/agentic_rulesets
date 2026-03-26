# Issue suppression comment should have the correct format

**Key:** `python:S7632`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

## How To Fix

Fix the syntax of issue suppression comments to follow the correct format.

For `# NOSONAR`:

  - Use `# NOSONAR` alone to suppress all issues on the line

  - Use `# NOSONAR()` with empty parentheses to suppress all issues

  - Use `# NOSONAR(ruleKey1, ruleKey2)` to suppress specific rules

  - Don’t use redundant commas in the parentheses, e.g. `# NOSONAR(,)`

  - The rule keys should only consist of alphanumeric characters, like `S7632` or `NoSonar`

  - Close all parentheses properly

For `# noqa`:

  - Use `# noqa` alone to suppress all issues on the line

  - Use `# noqa: rule1,rule2` to suppress specific rules (with or without spaces after colon)

  - Don’t use redundant commas in the comma-separated lists, e.g. `# noqa: ,rule1`

  - Don’t forget the colon (`:`) between `noqa` and the rule ID, and don’t use other punctuation

#### Noncompliant code example

```

def example():
    x = 1  # NOSONAR(  # Noncompliant
    y = 2  # NOSONAR(a,)  # Noncompliant
    z = 3  # NOSONAR)(  # Noncompliant
    a = 4  # NOSONAR(python:S7632)  # Noncompliant
    b = 5  # noqa: ,rule1  # Noncompliant
    c = 6  # noqa- rule1,rule2  # Noncompliant

```

#### Compliant solution

```

def example():
    x = 1  # NOSONAR
    y = 2  # NOSONAR(a)
    z = 3  # NOSONAR
    a = 4  # NOSONAR(S7632)
    b = 5  # noqa: rule1
    c = 6  # noqa: rule1,rule2

```

## Introduction

This rule raises an issue when issue suppression comments have an incorrect format or syntax.

## Resources

### Documentation

  - SonarQube documentation - [Managing your code issues](https://docs.sonarqube.org/latest/user-guide/issues/#header-4)

  - Flake8 documentation - [In-line Ignoring
  Errors](https://flake8.pycqa.org/en/latest/user/violations.html#in-line-ignoring-errors)

## Root Cause

Issue suppression comments like `# NOSONAR` and `# noqa` are essential tools for controlling code analysis. When these
comments have incorrect syntax, they may not work as expected, leading to confusion about which issues are actually suppressed.

Python code analysis supports two main suppression formats: - `# NOSONAR` - SonarQube’s suppression comment - `# noqa` -
Python’s standard "no quality assurance" comment

Each format has specific syntax rules. When these rules are violated, the suppression might fail silently or behave unexpectedly, making it unclear
whether issues are intentionally ignored or accidentally unsuppressed.

### What is the potential impact?

Incorrectly formatted suppression comments can lead to unintended code analysis behavior. Issues that developers think are suppressed might still
be reported, while malformed syntax might cause the analyzer to ignore more issues than intended. This creates confusion during code review and
reduces confidence in the analysis results.
