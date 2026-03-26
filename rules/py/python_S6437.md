# Credentials should not be hard-coded

**Key:** `python:S6437`
**Type:** VULNERABILITY
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** TRUSTWORTHY (RESPONSIBLE)

## Impacts

- **SECURITY**: BLOCKER

**Tags:** `cwe`

## How To Fix

**Revoke the secret**

Revoke any leaked secrets and remove them from the application source code.

Before revoking the secret, ensure that no other applications or processes are using it. Other usages of the secret will also be impacted when the
secret is revoked.

**Analyze recent secret use**

When available, analyze authentication logs to identify any unintended or malicious use of the secret since its disclosure date. Doing this will
allow determining if an attacker took advantage of the leaked secret and to what extent.

This operation should be part of a global incident response process.

**Use a secret vault**

A secret vault should be used to generate and store the new secret. This will ensure the secret’s security and prevent any further unexpected
disclosure.

Depending on the development platform and the leaked secret type, multiple solutions are currently available.

The following code example is noncompliant because it uses a hardcoded secret value.

#### Noncompliant code example

```

from requests_oauthlib.oauth2_session import OAuth2Session

scope = ['https://www.api.example.com/auth/example.data']

oauth = OAuth2Session(
    'example_client_id',
    redirect_uri='https://callback.example.com/uri',
    scope=scope)

token = oauth.fetch_token(
        'https://api.example.com/o/oauth2/token',
        client_secret='example_Password') # Noncompliant

```

#### Compliant solution

```

from os import environ
from requests_oauthlib.oauth2_session import OAuth2Session

scope = ['https://www.api.example.com/auth/example.data']

oauth = OAuth2Session(
    'example_client_id',
    redirect_uri='https://callback.example.com/uri',
    scope=scope)

password = environ.get('OAUTH_SECRET')

token = oauth.fetch_token(
        'https://api.example.com/o/oauth2/token',
        client_secret=password)

```

### How does this work?

While the noncompliant code example contains a hard-coded password, the compliant solution retrieves the secret’s value from its environment. This
allows to have an environment-dependent secret value and avoids storing the password in the source code itself.

Depending on the application and its underlying infrastructure, how the secret gets added to the environment might change.

## Resources

### Documentation

  - AWS Documentation - [What is AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html)

  - Azure Documentation - [Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/)

  - Google Cloud - [Secret Manager documentation](https://cloud.google.com/secret-manager/docs)

  - HashiCorp Developer - [Vault Documentation](https://developer.hashicorp.com/vault/docs)

### Standards

  - OWASP - [Top 10 2021 - Category A7 - Identification and
  Authentication Failures](https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/)

  - OWASP - [Top 10 2017 - Category A2 - Broken
  Authentication](https://owasp.org/www-project-top-ten/2017/A2_2017-Broken_Authentication)

  - CWE - [CWE-798 - Use of Hard-coded Credentials](https://cwe.mitre.org/data/definitions/798)

  - CWE - [CWE-259 - Use of Hard-coded Password](https://cwe.mitre.org/data/definitions/259)

## Introduction

Secret leaks often occur when a sensitive piece of authentication data is stored with the source code of an application. Considering the source
code is intended to be deployed across multiple assets, including source code repositories or application hosting servers, the secrets might get
exposed to an unintended audience.

## Root Cause

In most cases, trust boundaries are violated when a secret is exposed in a source code repository or an uncontrolled deployment environment.
Unintended people who don’t need to know the secret might get access to it. They might then be able to use it to gain unwanted access to associated
services or resources.

The trust issue can be more or less severe depending on the people’s role and entitlement.

### What is the potential impact?

The consequences vary greatly depending on the situation and the secret-exposed audience. Still, two main scenarios should be considered.

#### Financial loss

Financial losses can occur when a secret is used to access a paid third-party-provided service and is disclosed as part of the source code of
client applications. Having the secret, each user of the application will be able to use it without limit to use the third party service to their own
need, including in a way that was not expected.

This additional use of the secret will lead to added costs with the service provider.

Moreover, when rate or volume limiting is set up on the provider side, this additional use can prevent the regular operation of the affected
application. This might result in a partial denial of service for all the application’s users.

#### Application’s security downgrade

A downgrade can happen when the disclosed secret is used to protect security-sensitive assets or features of the application. Depending on the
affected asset or feature, the practical impact can range from a sensitive information leak to a complete takeover of the application, its hosting
server or another linked component.

For example, an application that would disclose a secret used to sign user authentication tokens would be at risk of user identity impersonation.
An attacker accessing the leaked secret could sign session tokens for arbitrary users and take over their privileges and entitlements.
