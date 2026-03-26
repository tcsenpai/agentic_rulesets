# Debugger statements should not be used

**Key:** `javascript:S1525`
**Type:** VULNERABILITY
**Severity:** MINOR
**Status:** DEPRECATED
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **SECURITY**: LOW

## Introduction

This rule is deprecated; use [S4507](/organizations/kynesyslabs/rules?open=javascript%3AS4507&rule_key=javascript%3AS4507) instead.

## Root Cause

The debugger statement can be placed anywhere in procedures to suspend execution. Using the debugger statement is similar to setting a breakpoint
in the code. By definition such statement must absolutely be removed from the source code to prevent any unexpected behavior or added vulnerability to
attacks in production.

### Noncompliant code example

```

for (i = 1; i<5; i++) {
  // Print i to the Output window.
  Debug.write("loop index is " + i);
  // Wait for user to resume.
  debugger;
}

```

### Compliant solution

```

for (i = 1; i<5; i++) {
  // Print i to the Output window.
  Debug.write("loop index is " + i);
}

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-debugger](https://eslint.org/docs/latest/rules/no-debugger)

- 
OWASP - [Top 10 2017 Category A3 - Sensitive Data Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

- 
CWE - [CWE-489 - Active Debug Code](https://cwe.mitre.org/data/definitions/489)
