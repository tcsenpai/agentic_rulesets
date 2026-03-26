# Flask secret keys should not be disclosed

**Key:** `python:S6779`
**Type:** VULNERABILITY
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** TRUSTWORTHY (RESPONSIBLE)

## Impacts

- **SECURITY**: BLOCKER

**Tags:** `cwe`, `flask`

## How To Fix

**Revoke the secret**

Revoke any leaked secrets and remove them from the application source code.

Before revoking the secret, ensure that no other applications or processes are using it. Other usages of the secret will also be impacted when the
secret is revoked.

In Flask, changing the secret value is sufficient to invalidate any data that it protected.

**Use a secret vault**

A secret vault should be used to generate and store the new secret. This will ensure the secret’s security and prevent any further unexpected
disclosure.

Depending on the development platform and the leaked secret type, multiple solutions are currently available.

#### Noncompliant code example

```

from flask import Flask

app = Flask(__name__)
app.config['SECRET_KEY'] = "secret"  # Noncompliant

```

#### Compliant solution

```

from flask import Flask
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ["SECRET_KEY"]

```

## Resources

### Standards

  - OWASP - [Top 10 2021 Category A7 - Identification and
  Authentication Failures](https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/)

  - OWASP - [Top 10 2017 Category A3 - Sensitive Data
  Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

  - CWE - [CWE-798 - Use of Hard-coded Credentials](https://cwe.mitre.org/data/definitions/798)

  - CWE - [CWE-259 - Use of Hard-coded Password](https://cwe.mitre.org/data/definitions/259)

  - STIG Viewer - [Application Security and
  Development: V-222642](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222642) - The application must not contain embedded authentication data.

### Documentation

  - Flask documentation - [Config - SECRET_KEY](https://flask.palletsprojects.com/en/2.3.x/config/#SECRET_KEY)

## Root Cause

In most cases, trust boundaries are violated when a secret is exposed in a source code repository or an uncontrolled deployment environment.
Unintended people who don’t need to know the secret might get access to it. They might then be able to use it to gain unwanted access to associated
services or resources.

The trust issue can be more or less severe depending on the people’s role and entitlement.

### What is the potential impact?

If a Flask secret key leaks to an unintended audience, it can have serious security implications for the corresponding application. The secret key
is used to sign cookies and other sensitive data so that an attacker could potentially use it to perform malicious actions.

For example, an attacker could use the secret key to create their own cookies that appear to be legitimate, allowing them to bypass authentication
and gain access to sensitive data or functionality.

In the worst-case scenario, an attacker could be able to execute arbitrary code on the application and take over its hosting server.

## Introduction

Secret leaks often occur when a sensitive piece of authentication data is stored with the source code of an application. Considering the source
code is intended to be deployed across multiple assets, including source code repositories or application hosting servers, the secrets might get
exposed to an unintended audience.
