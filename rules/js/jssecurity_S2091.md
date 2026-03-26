# XPath expressions should not be vulnerable to injection attacks

**Key:** `jssecurity:S2091`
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

XPath injections occur in an application when the application retrieves untrusted data and inserts it into an XML Path (XPath) query without
sanitizing it first.

### What is the potential impact?

In the context of a web application vulnerable to XPath injection:
  

  After discovering the injection point, attackers insert data into the vulnerable field to execute malicious commands in the affected XML
  documents.

The impact of this vulnerability depends on the importance of XML structures in the enterprise.
  

  In cases where organizations rely on XML structures for business-critical operations or where XML is used only for innocuous data transport, the
  severity of an attack ranges from critical to harmless.

Below are some real-world scenarios that illustrate some impacts of an attacker exploiting the vulnerability.

#### Data Leaks

A malicious XPath query allows direct data leakage from one or more databases. Although XML is not as widely used as it once was, this possibility
still exists with configuration files, for example.

#### Data deletion and denial of service

The malicious query allows the attacker to delete data in the affected XML documents.
  

  This threat is particularly insidious if the attacked organization does not maintain a disaster recovery plan (DRP) and if XML structures are
  considered important, as missing critical data can disrupt the regular operations of an organization.

## Resources

### Articles & blog posts

  - OWASP - [XPath Injection
  Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html#xpath-injection)

  - Ambionics - [XPath Injection
  Section of "Hacking WatchGuard Firewalls'](https://web.archive.org/web/20230602194100/https://www.ambionics.io/blog/hacking-watchguard-firewalls)

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-643 - Improper Neutralization of Data within XPath Expressions](https://cwe.mitre.org/data/definitions/643)

  - STIG Viewer - [Application Security and
  Development: V-222608](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222608) - The application must not be vulnerable to XML-oriented attacks.

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.

## How To Fix

The following examples demonstrate XPath injection vulnerabilities in a Node.js application using the `xpath` module for user
authentication against an XML database.

#### Noncompliant code example

```

const xpath = require('xpath');
const dom = require('@xmldom/xmldom').DOMParser;
const express = require('express');
const fs = require('fs');

const app = express();

app.post('/login', (req, res) => {
  const username = req.body.username;
  const password = req.body.password;

  // Load XML user database
  const xml = fs.readFileSync('users.xml', 'utf8');
  const doc = new dom().parseFromString(xml);

  const evaluator = xpath.parse(`/users/user[@username='${username}' and @password='${password}']`);

  const nodes = evaluator.select({
    node: doc,
  }); // Noncompliant

  if (nodes.length > 0) {
    res.json({ success: true, message: 'Login successful' });
  } else {
    res.status(401).json({ success: false, message: 'Invalid credentials' });
  }
});

```

#### Compliant solution

```

const xpath = require('xpath');
const dom = require('@xmldom/xmldom').DOMParser;
const express = require('express');
const fs = require('fs');

const app = express();

app.post('/login', (req, res) => {
  const username = req.body.username;
  const password = req.body.password;

  // Load XML user database
  const xml = fs.readFileSync('users.xml', 'utf8');
  const doc = new dom().parseFromString(xml);

  const evaluator = xpath.parse('/users/user[@username=$username and @password=$password]');

  const nodes = evaluator.select({
    node: doc,
    variables: {
      username: username,
      password: password
    }
  });

  if (nodes.length > 0) {
    res.json({ success: true, message: 'Login successful' });
  } else {
    res.status(401).json({ success: false, message: 'Invalid credentials' });
  }
});

```

### How does this work?

#### Parameterized Queries

For XPath injections, the cleanest way to do so is to use parameterized queries.

XPath allows for the usage of variables inside expressions in the form of `$variable`. XPath variables can be used to construct an XPath
query without needing to concatenate user arguments to the query at runtime. Here is an example of an XPath query with variables:

```

/users/user[@user=$user and @pass=$pass]

```

When the XPath query is executed, the user input is passed alongside it. During execution, when the values of the variables need to be known, a
resolver will return the correct user input for each variable. The contents of the variables are not considered application logic by the XPath
executor, and thus injection is not possible.

#### Validation

In case XPath parameterized queries are not available, the most secure way to protect against injections is to validate the input before using it
in an XPath query.

**Important**: The application must do this validation server-side. Validating this client-side is insecure.

Input can be validated in multiple ways:

  - By checking against a list of authorized and secure strings that the application is allowed to use in a query.

  - By ensuring user input is restricted to a specific range of characters (e.g., the regex `/^[a-zA-Z0-9]*$/` only allows alphanumeric
  characters.)

  - By ensuring user input does not include any XPath metacharacters, such as `"`, `'`, `/`, `@`,
  `=`, `*`, `[`, `]`, `(` and `)`.

If user input is not considered valid, it should be rejected as it is unsafe.
