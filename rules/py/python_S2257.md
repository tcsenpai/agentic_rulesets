# Using non-standard cryptographic algorithms is security-sensitive

**Key:** `python:S2257`
**Type:** SECURITY_HOTSPOT
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Tags:** `bad-practice`, `cwe`

## How To Fix

## Recommended Secure Coding Practices

  - Use a standard algorithm instead of creating a custom one.

## Sensitive Code Example

```

class CustomPasswordHasher(BasePasswordHasher):  # Sensitive
    # ...

```

## See

  - OWASP - [Top 10 2021 Category A2 - Cryptographic Failures](https://owasp.org/Top10/A02_2021-Cryptographic_Failures/)

  - OWASP - [Top 10 2017 Category A3 - Sensitive Data
  Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

  - CWE - [CWE-327 - Use of a Broken or Risky Cryptographic Algorithm](https://cwe.mitre.org/data/definitions/327)

## Root Cause

The use of a non-standard algorithm is dangerous because a determined attacker may be able to break the algorithm and compromise whatever data has
been protected. Standard algorithms like `Argon2PasswordHasher`, `BCryptPasswordHasher`, …​ should be used instead.

This rule tracks creation of `BasePasswordHasher` subclasses for Django applications.
