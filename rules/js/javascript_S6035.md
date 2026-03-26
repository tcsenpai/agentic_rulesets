# Single-character alternations in regular expressions should be replaced with character classes

**Key:** `javascript:S6035`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `regex`, `type-dependent`

## Root Cause

When an alternation contains multiple alternatives that consist of a single character, it can be rewritten as a character class. This should be
preferred because it is more efficient and can even help prevent stack overflows when used inside a repetition (see rule [S5998](/organizations/kynesyslabs/rules?open=javascript%3AS5998&rule_key=javascript%3AS5998)).

### Noncompliant code example

```

/a|b|c/; // Noncompliant

```

### Compliant solution

```

/[abc]/;
// or
/[a-c]/;

```
