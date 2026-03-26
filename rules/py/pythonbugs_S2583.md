# Conditionally executed code should be reachable

**Key:** `pythonbugs:S2583`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonbugs

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `cwe`, `pitfall`, `suspicious`, `unused`

## Introduction

Conditional expressions which are always `true` or `false` can lead to [unreachable code](https://en.wikipedia.org/wiki/Unreachable_code). To fix this issue, either update the condition or remove the unreachable
code.

## How To Fix

You should first decide whether the unreachable code is useful. If it is, then you should understand why the condition that leads to it is always
false, and correct logical errors. Otherwise, the code should be removed along with the condition.

#### Noncompliant code example

```

def foo(a, b):
    flag = True

    if (a and not a):  # Noncompliant
        doSomething()  # Never executed

    if (flag): # Noncompliant
        return "Result 1"
    return "Result 2" # Never executed

```

#### Compliant solution

```

def foo(a, b):
    if (a and not b):
        doSomething()

    return "Result 1"

```

### How does this work?

The first condition is always false. In this case, we decide that the call to `doSomething` is useful. The problem is then a bug in the
condition; for example, using `a` instead of `b`.

The second condition is always true. Here, we decided that the second return statement is not useful anymore. There may have been code manipulating
the variable `flag` that was previously removed. We can remove the unreachable code, the condition and the variable.

## Root Cause

Unreachable code is never executed, so it has no effect on the behaviour of the program. If it is not executed because it no longer serves a
purpose, then it adds unnecessary complexity. Otherwise, it indicates that there is a logical error in the condition.

### What is the potential impact?

Unreachable code affects maintainability. It is harder for programmers to read, understand and modify the code when some parts are unreachable. If
the code should be reachable instead, then the program may not always behave as intended.

### Exceptions

This rule will not raise an issue when

  -  The condition to reach the dead code is a boolean literal. 

  -  The unreachable code is a simple statement, such as `pass`.

## Resources

-  CWE - [CWE-570 - Expression is Always False](https://cwe.mitre.org/data/definitions/570) 

  -  CWE - [CWE-571 - Expression is Always True](https://cwe.mitre.org/data/definitions/571) 

  -  Wikipedia - [Unreachable code](https://en.wikipedia.org/wiki/Unreachable_code)
