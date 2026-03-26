# Disclosing fingerprints from web application technologies is security-sensitive

**Key:** `javascript:S5689`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Tags:** `cwe`, `express.js`

## How To Fix

## Recommended Secure Coding Practices

In general, it is recommended to keep internal technical information within
internal systems to control what attackers know about the underlying
architectures. This is known as the "need to know" principle.

The most effective solution is to remove version information disclosure from
what end users can see, such as the "x-powered-by" header.

This can be achieved directly through the web application code, server (nginx,
apache) or firewalls.

Disabling the server signature provides additional protection by reducing the
amount of information available to attackers. Note, however, that this does not
provide as much protection as regular updates and patches.

Security by obscurity is the least foolproof solution of all. It should never
be the only defense mechanism and should always be combined with other security
measures.

## Sensitive Code Example

In [Express.js](https://www.npmjs.com/package/express), version information is
disclosed by default in the `x-powered-by` HTTP header:

```

let express = require('express');

let example = express(); // Sensitive

example.get('/', function (req, res) {
  res.send('example')
});

```

## Compliant Solution

`x-powered-by` HTTP header should be disabled in
[Express.js](https://www.npmjs.com/package/express) with `app.disable`:

```

let express = require('express');

let example = express();
example.disable("x-powered-by");

```

Or with helmet’s [hidePoweredBy](https://www.npmjs.com/package/helmet) middleware:

```

let helmet = require("helmet");

let example = express();
example.use(helmet.hidePoweredBy());

```

## See

- 
OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

- 
[OWASP
 Testing Guide - OTG-INFO-008](https://owasp.org/www-project-web-security-testing-guide/stable/4-Web_Application_Security_Testing/01-Information_Gathering/08-Fingerprint_Web_Application_Framework.html) - Fingerprint Web Application Framework

- 
OWASP - [Top 10 2017 Category A6 - Security Misconfiguration](https://owasp.org/www-project-top-ten/2017/A6_2017-Security_Misconfiguration)

- 
CWE - [CWE-200 - Information Exposure](https://cwe.mitre.org/data/definitions/200)

## Root Cause

Disclosure of version information, usually overlooked by developers but disclosed by default
by the systems and frameworks in use, can pose a significant security risk
depending on the production environment.

Once this information is public, attackers can use it to identify potential
security holes or vulnerabilities specific to that version.

Furthermore, if the published version information indicates the use of outdated
or unsupported software, it becomes easier for attackers to exploit known
vulnerabilities. They can search for published vulnerabilities related to that
version and launch attacks that specifically target those vulnerabilities.

## Assess The Problem

## Ask Yourself Whether

- 
Version information is accessible to end users.

- 
Internal systems do not benefit from timely patch management workflows.

There is a risk if you answered yes to any of these questions.
