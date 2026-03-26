# Zero should not be a possible denominator

**Key:** `pythonbugs:S3518`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonbugs

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

**Tags:** `cwe`, `denial-of-service`

## How To Fix

The goal is to ensure that a zero value never reaches the denominator.

#### Noncompliant code example

```

def foo():
    z = 0
    if (unknown()):
        z = 4
        ...
    else:
        # (z is not reassigned to a non-zero value here)
        ...
    z = 1 / z # Noncompliant: divisor can be 0

```

#### Compliant solution

```

def foo():
    z = 0
    if (unknown()):
        z = 4
        ...
    else:
        z = 1
        ...
    z = 1 / z

```

#### Noncompliant code example

```

def report_average():
    sum = compute_sum()
    denominator = population()
    print(sum / denominator) # Noncompliant: divisor can be 0

def population():
    size = read_size()
    return size if size is not None else 0

```

#### Compliant solution

```

def report_average():
    sum = compute_sum()
    denominator = population()
    if denominator == 0:
      print("We have no data.")
    else:
      print(sum / denominator)

def population():
    size = read_size()
    return size if size is not None else 0

```

### How does this work?

One approach is to inspect every possible execution path that affects the denominator and adjust them such that none of them lead to a zero value.
The first example illustrates this by ensuring that for all the paths that can define the variable z, none assign it zero. Thus, we are sure that the
issue is fixed.

In other cases it might be necessary and safer to check and explicitly handle the case of a zero denominator. For instance, in the second example,
an error message is displayed to the user if the denominator is zero.

## Root Cause

A division (`/`) or modulo operation (`%`) by zero indicates a bug or logical error. This is because in Python, a division or
modulo operation where the denominator is zero always results in a `ZeroDivisionError` being raised.

### What is the potential impact?

Issues of this type interrupt the normal execution of a program, causing it to crash or putting it into an inconsistent state. Therefore, this
issue might impact the availability and reliability of your application, or even result in data loss.

If the computation of the denominator is tied to user input data, this issue can potentially even be exploited by attackers to disrupt your
application.

## Resources

### Documentation

  -  [Binary arithmetic operations](https://docs.python.org/3/reference/expressions.html#binary-arithmetic-operations) 

  -  [ZeroDivisionError](https://docs.python.org/3/library/exceptions.html#ZeroDivisionError) 

### Standards

  -  CWE - [CWE-369 - Divide by zero](https://cwe.mitre.org/data/definitions/369) 

  -  STIG Viewer - [Application Security and
  Development: V-222612](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222612) - The application must not be vulnerable to overflow attacks.

## Introduction

If the denominator to a division or modulo operation is zero, a `ZeroDivisionError` is raised.

This error will crash your program in most cases. To fix it, you need to ensure that the denominator value in all division operations is always
non-zero, or check the value against zero before performing the division.
