# Regular expressions should not be vulnerable to Denial of Service attacks

**Key:** `tssecurity:S2631`
**Type:** VULNERABILITY
**Severity:** CRITICAL
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** tssecurity

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **SECURITY**: HIGH

**Tags:** `cwe`, `denial-of-service`

## Resources

### Articles & blog posts

  - OWASP - [Regular expression Denial of Service -
  ReDoS](https://www.owasp.org/index.php/Regular_expression_Denial_of_Service_-_ReDoS)

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-400 - Uncontrolled Resource Consumption](https://cwe.mitre.org/data/definitions/400)

  - CWE - [CWE-1333 - Inefficient Regular Expression Complexity](https://cwe.mitre.org/data/definitions/1333)

  - STIG Viewer - [Application Security and
  Development: V-222594](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222594) - The application must restrict the ability to launch Denial of Service (DoS) attacks against itself or other information
  systems.

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.

  - STIG Viewer - [Application Security and
  Development: V-222667](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222667) - Protections against DoS attacks must be implemented.

## How To Fix (Node.js)

The following noncompliant code is vulnerable to Regex Denial of Service (ReDoS) because untrusted data is used as a regex to scan a string without
prior sanitization or validation.

#### Noncompliant code example

```

const express = require('express');

const app = express();

app.get('/lookup', (req, res) => {
  const regex = RegExp(req.query.regex); // Noncompliant

  if(regex.test(req.query.data)){
    res.send("It's a Match!");
  }else{
    res.send("Not a Match!");
  }
})

```

#### Compliant solution

```

const express = require('express');
const escapeStringRegexp = require('escape-string-regexp');

const app = express();

app.get('/lookup', (req, res) => {
  const regex = RegExp(escapeStringRegexp(req.query.regex));

  if(regex.test(req.query.data)){
    res.send("It's a Match!");
  }else{
    res.send("Not a Match!");
  }
})

```

### How does this work?

#### Sanitization and Validation

Metacharacters escape using native functions is a solution against regex injection.
  

  The escape function sanitizes the input so that the regular expression engine interprets these characters literally.

An allowlist approach can also be used by creating a list containing authorized and secure strings you want the application to use in a query.
  

  If a user input does not match an entry in this list, it should be considered unsafe and rejected.

**Important Note**: The application must sanitize and validate on the server side. Not on client-side front end.

Where possible, use *non-backtracking* regex engines, for example, Google’s [re2](https://github.com/google/re2).

In the compliant solution, the `escapeStringRegexp` function provided by the npm package `escape-string-regexp` escapes
metacharacters and escape sequences that could have broken the initially intended logic.

## Root Cause

Regular expression injections occur when the application retrieves untrusted data and uses it as a regex to pattern match a string with it.

Most regular expression search engines use *backtracking* to try all possible regex execution paths when evaluating an input. Sometimes this
can lead to performance problems also referred to as *catastrophic backtracking* situations.

### What is the potential impact?

In the context of a web application vulnerable to regex injection:
  

  After discovering the injection point, attackers insert data into the vulnerable field to make the affected component inaccessible.

Depending on the application’s software architecture and the injection point’s location, the impact may or may not be visible.

Below are some real-world scenarios that illustrate some impacts of an attacker exploiting the vulnerability.

#### Self Denial of Service

In cases where the complexity of the regular expression is exponential to the input size, a small, carefully-crafted input (for example, 20 chars)
can trigger *catastrophic backtracking* and cause a denial of service of the application.

Super-linear regex complexity can produce the same effects for a large, carefully crafted input (thousands of chars).

If the component jeopardized by this vulnerability is not a bottleneck that acts as a single point of failure (SPOF) within the application, the
denial of service might only affect the attacker who initiated it.

Such benign denial of service can also occur in architectures that rely heavily on containers and container orchestrators. Replication systems
would detect the failure of a container and automatically replace it.

#### Infrastructure SPOFs

However, a denial of service attack can be critical to the enterprise if it targets a SPOF component. Sometimes the SPOF is a software architecture
vulnerability (such as a single component on which multiple critical components depend) or an operational vulnerability (for example, insufficient
container creation capabilities or failures from containers to terminate).

In either case, attackers aim to exploit the infrastructure weakness by sending as many malicious payloads as possible, using potentially huge
offensive infrastructures.

These threats are particularly insidious if the attacked organization does not maintain a disaster recovery plan (DRP).
