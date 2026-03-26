# Nested blocks of code should not be left empty

**Key:** `typescript:S108`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `suspicious`

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-empty](https://eslint.org/docs/latest/rules/no-empty)

## Root Cause

An empty code block is confusing. It will require some effort from maintainers to determine if it is intentional or indicates the implementation is
incomplete.

```

for (let i = 0; i < length; i++) {}  // Noncompliant: is the block empty on purpose, or is code missing?

```

Removing or filling the empty code blocks takes away ambiguity and generally results in a more straightforward and less surprising code.

### Exceptions

The rule ignores:

- 
code blocks that contain comments

- 
`catch` blocks
