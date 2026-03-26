# Loops with at most one iteration should be refactored

**Key:** `python:S1751`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `bad-practice`, `confusing`

## Root Cause

A loop with at most one iteration is equivalent to the use of an `if` statement to conditionally execute one piece of code. No developer
expects to find such a use of a loop statement. If the initial intention of the author was really to conditionally execute one piece of code, an
`if` statement should be used instead.

At worst that was not the initial intention of the author and so the body of the loop should be fixed to use the nested `return`,
`break` or `raise` statements in a more appropriate way.

### Noncompliant code example

```

while node is not None:
  node = node.parent()
  print(node)
  break

```

### Compliant solution

```

while node is not None:
  node = node.parent()
  print(node)

```
