# Secrets should not be hard-coded

**Key:** `typescript:S6418`
**Type:** VULNERABILITY
**Severity:** BLOCKER
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** TRUSTWORTHY (RESPONSIBLE)

## Impacts

- **SECURITY**: BLOCKER

**Tags:** `cwe`

## Resources

- 
OWASP - [Top 10 2021 Category A7 - Identification and
Authentication Failures](https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/)

- 
OWASP - [Top 10 2017 Category A2 - Broken Authentication](https://owasp.org/www-project-top-ten/2017/A2_2017-Broken_Authentication)

- 
CWE - [CWE-798 - Use of Hard-coded Credentials](https://cwe.mitre.org/data/definitions/798)

- 
MSC - [MSC03-J - Never hard code sensitive information](https://wiki.sei.cmu.edu/confluence/x/OjdGBQ)

## How To Fix

Secrets should be stored in a configuration file that is not committed to the code repository, in a database, or managed by your cloud
provider’s secrets management service. If a secret is exposed in the source code, it must be rotated immediately.

### Code Examples

#### Noncompliant code example

```

const API_KEY = "1234567890abcdef"  // Noncompliant

const response = await fetch("https://api.my-service/v1/users", {
  headers: {
    Authorization: `Bearer ${API_KEY}`,
  },
});

```

#### Compliant solution

```

const API_KEY = process.env.API_KEY;

const response = await fetch("https://api.my-service/v1/users", {
  headers: {
    Authorization: `Bearer ${API_KEY}`,
  },
});

```

## Root Cause

Hard-coding secrets in source code or binaries makes it easy for attackers to extract sensitive information, especially in distributed or
open-source applications. This practice exposes credentials and tokens, increasing the risk of unauthorized access and data breaches.

This rule detects variables/fields having a name matching a list of words (secret, token, credential, auth, api[_.-]?key) being assigned a
pseudorandom hard-coded value.
The pseudorandomness of the hard-coded value is based on its entropy and the probability to be human-readable. The randomness sensibility can be
adjusted if needed. Lower values will detect less random values, raising potentially more false positives.

## Parameters

### `secretWords`
Comma separated list of words identifying potential secrets
- **Type:** STRING
- **Default:** `api[_.-]?key,auth,credential,secret,token`

### `randomnessSensibility`
Minimum shannon entropy threshold of the secret
- **Type:** STRING
- **Default:** `5.0`
