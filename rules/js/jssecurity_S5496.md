# Server-side templates should not be vulnerable to injection attacks

**Key:** `jssecurity:S5496`
**Type:** VULNERABILITY
**Severity:** BLOCKER
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** jssecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: BLOCKER

**Tags:** `cwe`, `python3`

## Root Cause

Server-side template injections occur when an application retrieves data from a user or a third-party service and inserts it into a template,
without sanitizing it first.

If an application contains a template that is vulnerable to injections, it is exposed to attacks that target the underlying rendering server.

A user with malicious intent can create requests that will cause the template to change its logic into unwanted behavior.

### What is the potential impact?

An attacker exploiting a server-side template injection vulnerability will be able to execute arbitrary commands on the underlying operating
system.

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

## How To Fix (Handlebars.js)

#### Noncompliant code example

The following code is vulnerable to a Server-Side Template Injection (SSTI) attack because it builds the template source string directly from user
input.

An attacker can inject Handlebars block expressions to execute code on the back-end server.
  

  Most of the time, executing code on the back-end server means achieving intrusion. However, an intrusion can set off security alarms. For more
  discretion, attacker can leak directly accessible data, such as potential keys stored in the render context.

For example, sending `{{#each this}}{{@key}}:{{this}} {{/each}}` as the `name` parameter produces the source
`<p>Hello {{#each this}}{{@key}}:{{this}} {{/each}}</p>`, which the engine evaluates and renders as `Hello
secret:api-key-1234`, leaking every key-value pair in the context.

```

const handlebars = require("handlebars");
const express    = require("express");
const app        = express();

app.get('/example', (req, res) => {
    const name = req.query.name;
    const source   = "<p>Hello " + name + "</p>";
    const template = handlebars.compile(source); // Noncompliant
    res.send(template(
      {
        secret: "api-key-1234"
      }));
      // secret is harcoded for the sake of the example,
      // but it could be any sensitive data stored in the context
});

```

#### Compliant solution

```

const handlebars = require("handlebars");
const express    = require("express");
const app        = express();

app.get('/example', (req, res) => {
    const name = req.query.name;
    const source   = "<p>Hello {{name}}</p>";
    const template = handlebars.compile(source);
    res.send(template({
      name: name,
      secret: process.env.SOME_SECRET
    }));
});

```

### How does this work?

#### Use template variables

The compliant code example uses a template binding to pass user information to the template. The rendering engine then ensures that this tainted
data is processed in a way that will not change the template semantics.

## Resources

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-94 - Improper Control of Generation of Code](https://cwe.mitre.org/data/definitions/94)

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.
