# Non-empty statements should change control flow or have at least one side-effect

**Key:** `typescript:S905`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `cwe`, `unused`

## Introduction

Statements with no side effects and no change of control flow do not contribute to the functionality of the code and can indicate a programming
error.

## Root Cause

When writing code, it is important to ensure that each statement serves a purpose and
contributes to the overall functionality of the program. When they have no side effects or do not change the control flow, they can either indicate a
programming error or be redundant:

1. 
The code does not behave as intended: The statements are
expected to have an effect but they do not. This can be
caused by mistyping, copy-and-paste errors, etc.

2. 
The statements are residual after a refactoring.

### Exceptions

The rule does not raise an issue on statements containing only a semicolon (`;`).

## How To Fix

Identify statements that do not contribute to the functionality of the code
and verify if they are intended to be part of the logic.
If they are, there is a bug to be fixed. If they are not, then they are redundant
and should be removed.

#### Noncompliant code example

```

function getResult() {
    let result = 42;
    if (shouldBeZero()) {
        result == 0; // Noncompliant: no side effect, was an assignment intended?
    }
    return result;
}

```

```

var msg = "Hello, "
  "World!"; // Noncompliant; have we forgotten '+' operator on previous line?

```

#### Compliant solution

```

function getResult() {
    let result = 42;
    if (shouldBeZero()) {
        result = 0; // Compliant
    }
    return result;
}

```

```

var msg = "Hello, " +
  "World!"; // Compliant

```

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-unused-expressions](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-unused-expressions.mdx)

### Standards

- 
CWE - [CWE-482 Comparing instead of Assigning](https://cwe.mitre.org/data/definitions/482)
