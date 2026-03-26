# Using pseudorandom number generators (PRNGs) is security-sensitive

**Key:** `typescript:S2245`
**Type:** SECURITY_HOTSPOT
**Severity:** CRITICAL
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `cwe`

## How To Fix

## Recommended Secure Coding Practices

- 
Use a cryptographically secure pseudorandom number generator (CSPRNG) like `crypto.getRandomValues()`.

- 
Use the generated random values only once.

- 
You should not expose the generated random value. If you have to store it, make sure that the database or file is secure.

## Sensitive Code Example

```

const val = Math.random(); // Sensitive
// Check if val is used in a security context.

```

## Compliant Solution

```

// === Client side ===
const crypto = window.crypto || window.msCrypto;
var array = new Uint32Array(1);
crypto.getRandomValues(array);

// === Server side ===
const crypto = require('crypto');
const buf = crypto.randomBytes(1);

```

## See

- 
OWASP - [Secure Random
Number Generation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html#secure-random-number-generation)

- 
OWASP - [Top 10 2021 Category A2 - Cryptographic Failures](https://owasp.org/Top10/A02_2021-Cryptographic_Failures/)

- 
OWASP - [Top 10 2017 Category A3 - Sensitive Data Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

- 
CWE - [CWE-338 - Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)](https://cwe.mitre.org/data/definitions/338)

- 
CWE - [CWE-330 - Use of Insufficiently Random Values](https://cwe.mitre.org/data/definitions/330)

- 
CWE - [CWE-326 - Inadequate Encryption Strength](https://cwe.mitre.org/data/definitions/326)

- 
CWE - [CWE-1241 - Use of Predictable Algorithm in Random Number Generator](https://cwe.mitre.org/data/definitions/1241)

## Root Cause

PRNGs are algorithms that produce sequences of numbers that only approximate true randomness. While they are suitable for applications like
simulations or modeling, they are not appropriate for security-sensitive contexts because their outputs can be predictable if the internal state is
known.

In contrast, cryptographically secure pseudorandom number generators (CSPRNGs) are designed to be secure against prediction attacks. CSPRNGs use
cryptographic algorithms to ensure that the generated sequences are not only random but also unpredictable, even if part of the sequence or the
internal state becomes known. This unpredictability is crucial for security-related tasks such as generating encryption keys, tokens, or any other
values that must remain confidential and resistant to guessing attacks.

For example, the use of non-cryptographic PRNGs has led to vulnerabilities such as:

- 
[CVE-2013-6386](https://www.cve.org/CVERecord?id=CVE-2013-6386)

- 
[CVE-2006-3419](https://www.cve.org/CVERecord?id=CVE-2006-3419)

- 
[CVE-2008-4102](https://www.cve.org/CVERecord?id=CVE-2008-4102)

When software generates predictable values in a context requiring unpredictability, it may be possible for an attacker to guess the next value that
will be generated, and use this guess to impersonate another user or access sensitive information. Therefore, it is critical to use CSPRNGs in any
security-sensitive application to ensure the robustness and security of the system.

As the `Math.random()` function relies on a weak pseudorandom number generator, this function should not be used for security-critical
applications or for protecting sensitive data. In such context, a cryptographically strong pseudorandom number generator (CSPRNG) should be used
instead.

## Assess The Problem

## Ask Yourself Whether

- 
the code using the generated value requires it to be unpredictable. It is the case for all encryption mechanisms or when a secret value, such as a
password, is hashed.

- 
the function you use is a non-cryptographic PRNG.

- 
the generated value is used multiple times.

- 
an attacker can access the generated value.

There is a risk if you answered yes to any of those questions.
