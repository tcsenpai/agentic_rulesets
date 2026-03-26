# "alert(...)" should not be used

**Key:** `javascript:S1442`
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

`alert(...)` as well as `confirm(...)` and `prompt(...)` can be useful for debugging during development, but in
production mode this kind of pop-up could expose sensitive information to attackers, and should never be displayed.

### Noncompliant code example

```

if(unexpectedCondition) {
  alert("Unexpected Condition");
}

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-alert](https://eslint.org/docs/latest/rules/no-alert)

- 
OWASP - [Top 10 2017 Category A3 - Sensitive Data Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

- 
CWE - [CWE-489 - Active Debug Code](https://cwe.mitre.org/data/definitions/489)
