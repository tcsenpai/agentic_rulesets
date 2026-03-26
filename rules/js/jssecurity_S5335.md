# Imports should not be vulnerable to injection attacks

**Key:** `jssecurity:S5335`
**Type:** VULNERABILITY
**Severity:** BLOCKER
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** jssecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: BLOCKER

**Tags:** `cwe`

## Root Cause

Injection attacks on dynamic module loading occur when an application retrieves data from a user or a third-party service and passes it to a
`require()` or `import()` call without sanitizing it first.

If an application contains a `require()` or `import()` call that is vulnerable to injections, it is exposed to attacks that
target the underlying server.

### What is the potential impact?

A user with malicious intent can create requests that will cause the dynamic inclusion expression to leak valuable data or achieve remote code
execution on the server.

After creating the malicious request, the attacker can attack the servers affected by this vulnerability without relying on any prerequisites.

The impact depends on the access control measures taken on the target system OS. In the worst-case scenario, the process runs with root privileges,
and therefore any OS commands or programs may be affected.

Below are some real-world scenarios that illustrate some impacts of an attacker exploiting the vulnerability.

#### Denial of service and data leaks

In this scenario, the attack aims to disrupt the organization’s activities and profit from data leaks.

An attacker could, for example:

  - download the internal server’s data, most likely to sell it

  - modify data, send malware

  - stop services or exhaust resources (with fork bombs for example)

This threat is particularly insidious if the attacked organization does not maintain a disaster recovery plan (DRP).

#### Root privilege escalation and pivot

In this scenario, the attacker can do everything described in the previous section. The difference is that the attacker also manages to elevate
their privileges to an administrative level and attacks other servers.

Here, the impact depends on how much the target company focuses on its Defense In Depth. For example, the entire infrastructure can be compromised
by a combination of OS injections and **misconfiguration** of:

  - Docker or Kubernetes clusters

  - cloud services

  - network firewalls and routing

  - OS access control

## How To Fix

#### Noncompliant code example

```

const express = require('express');
const app = express();

app.get('/module', (req, res) => {
  const moduleName = req.query.name;
  const mod = require(moduleName); // Noncompliant
  res.json(mod.getData());
});

```

#### Compliant solution

```

const express = require('express');
const app = express();

const MODULE_ALLOW_LIST = ['home', 'dashboard', 'profile', 'settings'];

app.get('/module', (req, res) => {
  const moduleName = req.query.name;
  if (MODULE_ALLOW_LIST.includes(moduleName)) {
    const mod = require('./modules/' + moduleName);
    res.json(mod.getData());
  }
});

```

### How does this work?

#### Pre-Approved files

The cleanest way to avoid this defect is to validate the input before using it in a dynamic file inclusion expression.

Create a list of authorized and secure files or modules that you want the application to be able to load with dynamic file inclusion expressions.
  

  If a user input does not match an entry in this list, it should be rejected because it is considered unsafe.

**Important note**: The application must do validation on the server side. Not on client-side front-ends.

## Resources

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2021 Category A8 - Software and Data Integrity
  Failures](https://owasp.org/Top10/A08_2021-Software_and_Data_Integrity_Failures/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-97 - Improper Neutralization of Server-Side Includes (SSI) Within a Web
  Page](https://cwe.mitre.org/data/definitions/97)

  - CWE - [CWE-98 - Improper Control of Filename for Include/Require Statement in PHP Program
  ('PHP Remote File Inclusion')](https://cwe.mitre.org/data/definitions/98)

  - CWE - [CWE-829 - Inclusion of Functionality from Untrusted Control Sphere](https://cwe.mitre.org/data/definitions/829)

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.
