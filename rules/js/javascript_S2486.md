# Exceptions should not be ignored

**Key:** `javascript:S2486`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `cwe`, `error-handling`, `suspicious`

## Resources

- 
OWASP - [Top 10 2021 Category A9 - Security Logging and Monitoring
Failures](https://owasp.org/Top10/A09_2021-Security_Logging_and_Monitoring_Failures/)

- 
OWASP - [Top 10 2017 Category A10 - Insufficient
Logging & Monitoring](https://owasp.org/www-project-top-ten/2017/A10_2017-Insufficient_Logging%2526Monitoring)

- 
CWE - [CWE-390 - Detection of Error Condition Without Action](https://cwe.mitre.org/data/definitions/390)

## Root Cause

When exceptions occur, it is usually a bad idea to simply ignore them. Instead, it is better to handle them properly, or at least to log them.

### Noncompliant code example

```

function f() {
  try {
    doSomething();
  } catch (err) {
  }
}

```

### Compliant solution

```

function f() {
  try {
    doSomething();
  } catch (err) {
    console.log(`Exception while doing something: ${err}`);
  }
}

```
