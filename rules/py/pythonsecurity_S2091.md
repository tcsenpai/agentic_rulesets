# XPath expressions should not be vulnerable to injection attacks

**Key:** `pythonsecurity:S2091`
**Type:** VULNERABILITY
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonsecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: BLOCKER

**Tags:** `cwe`

## Resources

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-643 - Improper Neutralization of Data within XPath Expressions](https://cwe.mitre.org/data/definitions/643)

  - STIG Viewer - [Application Security and
  Development: V-222608](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222608) - The application must not be vulnerable to XML-oriented attacks.

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.

## How To Fix (Python Standard Library)

The following noncompliant code is vulnerable to XPath injection because untrusted data is concatenated to an XPath query without prior validation.
Although `xml.etree.ElementTree` only supports a subset of XPath syntax, exploitation can still be possible.

#### Noncompliant code example

```

from xml.etree import ElementTree
from flask import request

@app.route('/authenticate')
def authenticate():
    username = request.args['username']
    password = request.args['password']
    expression = "./users/user[@name='" + username + "'][@pass='" + password + "']"
    tree = ElementTree.parse('resources/users.xml')

    if tree.find(expression) is None:
        return "Invalid credentials", 401
    else:
        return "Success", 200

```

#### Compliant solution

```

import re
from xml.etree import ElementTree
from flask import request

tree = ElementTree.parse('resources/users.xml')

@app.route('/authenticate')
def authenticate():
    username = request.args['username']
    password = request.args['password']

    if re.match("^[a-zA-Z0-9]*$", username) is None or re.match("^[a-zA-Z0-9]*$", password) is None:
        return "Username or password contains invalid characters", 400

    expression = "./users/user[@name='" + username + "'][@pass='" + password + "']"
    tree = ElementTree.parse('resources/users.xml')

    if tree.find(expression) is None:
        return "Invalid credentials", 401
    else:
        return "Success", 200

```

### How does this work?

As a rule of thumb, the best approach to protect against injections is to systematically ensure that untrusted data cannot break out of the
initially intended logic.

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

It is not possible to construct parameterized queries using only the Python Standard Library.
  

  Please use [lxml](https://pypi.org/project/lxml/) instead, which allows for parameterized queries using the
  `ElementTree.xpath()` method.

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

In the example, we ensure that the username and password only contain alphanumeric characters by doing a regex match before executing the XPath
query.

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

## How To Fix (lxml)

The following noncompliant code is vulnerable to XPath injection because untrusted data is concatenated to an XPath query without prior
validation.

#### Noncompliant code example

```

from flask import request
from lxml import etree

@app.route('/authenticate')
def authenticate():
    username = request.args['username']
    password = request.args['password']
    expression = "./users/user[@name='" + username + "' and @pass='" + password + "']"
    tree = etree.parse('resources/users.xml')

    if tree.find(expression) is None:
        return "Invalid credentials", 401
    else:
        return "Success", 200

```

#### Compliant solution

```

from flask import request
from lxml import etree

@app.route('/authenticate')
def authenticate():
    username = request.args['username']
    password = request.args['password']
    expression = "./users/user[@name=$username and @pass=$password]"
    tree = etree.parse('resources/users.xml')

    if tree.xpath(expression, username=username, password=password) is None:
        return "Invalid credentials", 401
    else:
        return "Success", 200

```

### How does this work?

As a rule of thumb, the best approach to protect against injections is to systematically ensure that untrusted data cannot break out of the
initially intended logic.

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

In the example, the username and password are passed as [XPath variables](https://lxml.de/xpathxslt.html#:~:text=The%20xpath()%20method%20has%20support%20for%20XPath%20variables%3A) rather than
concatenated to the XPath query. By using a parameterized query, injection is successfully prevented.
