# LDAP queries should not be vulnerable to injection attacks

**Key:** `pythonsecurity:S2078`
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

## Root Cause

LDAP injections occur in an application when the application retrieves untrusted data and inserts it into an LDAP query without sanitizing it
first.

An LDAP injection can either be basic or blind, depending on whether the server’s fetched data is directly returned in the web application’s
response.
  

  The absence of the corresponding response for the malicious request on the application is not a barrier to exploitation. Thus, it must be treated
  the same way as basic LDAP injections.

### What is the potential impact?

In the context of a web application vulnerable to LDAP injection: after discovering the injection point, attackers insert data into the vulnerable
field to execute malicious LDAP commands.

The impact of this vulnerability depends on how vital LDAP servers are to the organization.

Below are some real-world scenarios that illustrate some impacts of an attacker exploiting the vulnerability.

#### Data leakage or corruption

In typical scenarios where systems perform innocuous LDAP operations to find users or create inventories, an LDAP injection could result in data
leakage or corruption.

#### Privilege escalation

A malicious LDAP query could allow an attacker to impersonate a low-privileged user or an administrator in scenarios where systems perform
authorization checks or authentication.

Attackers use this vulnerability to find multiple footholds on target organizations by gathering authentication bypasses.

## How To Fix (python-ldap)

The following noncompliant code is vulnerable to LDAP injection because untrusted data is concatenated to an LDAP query without prior sanitization
or validation.

#### Noncompliant code example

```

from flask import request
import ldap

@app.route("/user")
def user():
    username =  request.args['username']

    search_filter = "(&(objectClass=user)(uid="+username+"))"

    ldap_connection = ldap.initialize("ldap://localhost:389")
    user = ldap_connection.search_s("dc=example,dc=org", ldap.SCOPE_SUBTREE, search_filter) # Noncompliant

    return user[0]

```

#### Compliant solution

```

from flask import request
import ldap

@app.route("/user")
def user():
    username = ldap.filter.escape_filter_chars(request.args['username'])

    search_filter = "(&(objectClass=user)(uid="+username+"))"

    ldap_connection = ldap.initialize("ldap://localhost:389")
    user = ldap_connection.search_s("dc=example,dc=org", ldap.SCOPE_SUBTREE, search_filter)

    return user[0]

```

### How does this work?

As a rule of thumb, the best approach to protect against injections is to systematically ensure that untrusted data cannot break out of the
initially intended logic.

For LDAP injection, the cleanest way to do so is to use parameterized queries if it is available for your use case.

Another approach is to sanitize the input before using it in an LDAP query. Input sanitization should be primarily done using native libraries.

Alternatively, validation can be implemented using an allowlist approach by creating a list of authorized and secure strings you want the
application to use in a query. If a user input does not match an entry in this list, it should be rejected because it is considered unsafe.

**Important note**: The application must sanitize and validate on the server-side. Not on client-side front-ends.

The most fundamental security mechanism is the restriction of LDAP metacharacters.

For **Distinguished Names** (DN), special characters that need to be escaped include:

  - `\`

  - `#`

  - `+`

  - `<`

  - `>`

  - `,`

  - `;`

  - `"`

  - `=`

For **Search Filters**, special characters that need to be escaped include:

  - `*`

  - `(`

  - `)`

  - `\`

  - `null`

For Python, the python-ldap library functions [`escape_filter_chars`](https://www.python-ldap.org/en/python-ldap-3.3.0/reference/ldap-filter.html) and [`escape_dn_chars`](https://www.python-ldap.org/en/python-ldap-3.3.0/reference/ldap-dn.html?highlight=escape_dn#ldap.dn.escape_dn_chars)
allow sanitizing these characters.

In the compliant solution example, the `escape_filter_chars` is used to sanitize the search filter concatenated input.

## Resources

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - IETF - [RFC 4514 - LDAP: String Representation of Distinguished Names](https://www.ietf.org/rfc/rfc4514.txt)

  - IETF - [RFC 4515 - LDAP: String Representation of Search Filters](https://www.ietf.org/rfc/rfc4515.txt)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-90 - Improper Neutralization of Special Elements used in an LDAP Query ('LDAP
  Injection')](https://cwe.mitre.org/data/definitions/90)

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.
