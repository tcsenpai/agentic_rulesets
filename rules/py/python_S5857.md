# Character classes should be preferred over reluctant quantifiers in regular expressions

**Key:** `python:S5857`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `regex`

## Root Cause

Using reluctant quantifiers (also known as lazy or non-greedy quantifiers) in patterns can often lead to needless backtracking, making the regex
needlessly inefficient and potentially vulnerable to [catastrophic backtracking](https://www.regular-expressions.info/catastrophic.html).
Particularly when using `.*?` or `.+?` to match anything up to some terminating character, it is usually a better idea to
instead use a greedily or quantified negated character class containing the terminating character. For example `<.+?>` should be
replaced with `<[^>]*>` or `<[^>]+>`.

### Noncompliant code example

```

r'<.+?>'
r'".*?"'

```

### Compliant solution

```

r'<[^>]+>'
r'"[^"]*"'

```

### Exceptions

This rule only applies in cases where the reluctant quantifier can easily be replaced with a negated character class. That means the repetition has
to be terminated by a single character or character class. Patterns such as the following, where the alternatives without reluctant quantifiers are
more complicated, are therefore not subject to this rule:

```

/<!--.*?-->/
-/\*.*?\*/-

```
