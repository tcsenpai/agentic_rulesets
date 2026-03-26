# Delivering code in production with debug features activated is security-sensitive

**Key:** `typescript:S4507`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `cwe`, `debug`, `error-handling`, `express.js`, `user-experience`

## Root Cause

Development tools and frameworks usually have options to make debugging easier for developers. Although these features are useful during
development, they should never be enabled for applications deployed in production. Debug instructions or error messages can leak detailed information
about the system, like the application’s path or file names.

## Assess The Problem

## Ask Yourself Whether

- 
The code or configuration enabling the application debug features is deployed on production servers or distributed to end users.

- 
The application runs by default with debug features activated.

There is a risk if you answered yes to any of those questions.

## How To Fix

## Recommended Secure Coding Practices

Do not enable debugging features on production servers or applications distributed to end users.

## Sensitive Code Example

[errorhandler Express.js middleware](https://www.npmjs.com/package/errorhandler) should not be used in production:

```

const express = require('express');
const errorhandler = require('errorhandler');

let app = express();
app.use(errorhandler()); // Sensitive

```

## Compliant Solution

[errorhandler Express.js middleware](https://www.npmjs.com/package/errorhandler) used only in development mode:

```

const express = require('express');
const errorhandler = require('errorhandler');

let app = express();

if (process.env.NODE_ENV === 'development') {
  app.use(errorhandler());
}

```

## See

- 
OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

- 
OWASP - [Top 10 2017 Category A3 - Sensitive Data Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

- 
CWE - [CWE-489 - Active Debug Code](https://cwe.mitre.org/data/definitions/489)

- 
CWE - [CWE-215 - Information Exposure Through Debug Information](https://cwe.mitre.org/data/definitions/215)
