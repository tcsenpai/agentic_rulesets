# Variables should not be self-assigned

**Key:** `typescript:S1656`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

## Root Cause

There is no reason to re-assign a variable to itself. Either this statement is redundant and should be removed, or the re-assignment is a mistake
and some other value or variable was intended for the assignment instead.

### Noncompliant code example

```

function setName(name) {
    name = name;
}

```

### Compliant solution

```

function setName(name) {
    this.name = name;
}

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-self-assign](https://eslint.org/docs/latest/rules/no-self-assign)
