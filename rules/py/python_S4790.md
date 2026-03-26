# Using weak hashing algorithms is security-sensitive

**Key:** `python:S4790`
**Type:** SECURITY_HOTSPOT
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Tags:** `cwe`

## How To Fix

## Recommended Secure Coding Practices

Safer alternatives, such as `SHA-256`, `SHA-512`, `SHA-3` are recommended, and for password hashing, it’s even
better to use algorithms that do not compute too "quickly", like `bcrypt`, `scrypt`, `argon2` or `pbkdf2`
because it slows down `brute force attacks`.

## Sensitive Code Example

```

import hashlib
m = hashlib.md5() // Sensitive

```

```

import hashlib
m = hashlib.sha1() // Sensitive

```

```

import md5 // Sensitive and deprecated since Python 2.5; use the hashlib module instead.
m = md5.new()

import sha // Sensitive and deprecated since Python 2.5; use the hashlib module instead.
m = sha.new()

```

## Compliant Solution

```

import hashlib
m = hashlib.sha512() // Compliant

```

## See

  - OWASP - [Top 10 2021 Category A2 - Cryptographic Failures](https://owasp.org/Top10/A02_2021-Cryptographic_Failures/)

  - OWASP - [Top 10 2017 Category A3 - Sensitive Data
  Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

  - OWASP - [Top 10 2017 Category A6 - Security
  Misconfiguration](https://owasp.org/www-project-top-ten/2017/A6_2017-Security_Misconfiguration)

  - CWE - [CWE-1240 - Use of a Risky Cryptographic Primitive](https://cwe.mitre.org/data/definitions/1240)

## Root Cause

Cryptographic hash algorithms such as `MD2`, `MD4`, `MD5`, `MD6`, `HAVAL-128`,
`DSA` (which uses `SHA-1`), `RIPEMD`, `RIPEMD-128`, `RIPEMD-160`and `SHA-1` are no
longer considered secure, because it is possible to have `collisions` (little computational effort is enough to find two or more different
inputs that produce the same hash).

Message authentication code (MAC) algorithms such as `HMAC-MD5` or `HMAC-SHA1` use weak hash functions as building blocks.
Although they are not all proven to be weak, they are considered legacy algorithms and should be avoided.

## Assess The Problem

## Ask Yourself Whether

The hashed value is used in a security context like:

  - User-password storage.

  - Security token generation (used to confirm e-mail when registering on a website, reset password, etc …​).

  - To compute some message integrity.

There is a risk if you answered yes to any of those questions.
