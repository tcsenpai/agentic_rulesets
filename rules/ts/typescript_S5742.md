# Disabling Certificate Transparency monitoring is security-sensitive

**Key:** `typescript:S5742`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** DEPRECATED
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

## How To Fix

## Recommended Secure Coding Practices

Implement [Expect-CT](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Expect-CT) HTTP header which instructs the web browser
to check [public CT logs](https://www.certificate-transparency.org/known-logs) in order to verify if the website appears inside and if it
is not, the browser will block the request and display a warning to the user.

## Sensitive Code Example

In Express.js application the code is sensitive if the [expect-ct](https://www.npmjs.com/package/expect-ct) middleware is disabled:

```

const express = require('express');
const helmet = require('helmet');

let app = express();

app.use(
    helmet({
      expectCt: false // Sensitive
    })
);

```

## Compliant Solution

In Express.js application the [expect-ct](https://www.npmjs.com/package/expect-ct) middleware is the standard way to implement
expect-ct. Usually, the deployment of this policy starts with the report only mode (`enforce: false`) and with a low `maxAge`
(the number of seconds the policy will apply) value and next if everything works well it is recommended to block future connections that violate
Expect-CT policy (`enforce: true`) and greater value for maxAge directive:

```

const express = require('express');
const helmet = require('helmet');

let app = express();

app.use(helmet.expectCt({
  enforce: true,
  maxAge: 86400
})); // Compliant

```

## See

- 
OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

- 
OWASP - [Top 10 2017 Category A3 - Sensitive Data Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

- 
[developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/Security/Certificate_Transparency) - Certificate Transparency

- 
[wikipedia.org](https://en.wikipedia.org/wiki/Certificate_authority) - Certificate Authority

## Root Cause

This rule is deprecated, and will eventually be removed.

[Certificate Transparency](https://developer.mozilla.org/en-US/docs/Web/Security/Certificate_Transparency) (CT) is an open-framework to
protect against identity theft when  certificates are issued. [Certificate
Authorities](https://en.wikipedia.org/wiki/Certificate_authority) (CA) electronically sign certificate after verifying the identify of the certificate owner. Attackers use, among other things, social
engineering attacks to trick a CA to correctly verifying a spoofed identity/forged certificate.

CAs implement Certificate Transparency framework to publicly log the records of newly issued certificates, allowing the public and in particular
the identity owner to monitor these logs to verify that his identify was not usurped.

## Assess The Problem

## Ask Yourself Whether

- 
The website identity is valuable and well-known, therefore prone to theft.

There is a risk if you answered yes to this question.
