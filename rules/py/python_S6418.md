# Secrets should not be hard-coded

**Key:** `python:S6418`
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

## Root Cause

Hard-coding secrets in source code or binaries makes it easy for attackers to extract sensitive information, especially in distributed or
open-source applications. This practice exposes credentials and tokens, increasing the risk of unauthorized access and data breaches.

This rule detects variables/fields having a name matching a list of words (secret, token, credential, auth, api[_.-]?key) being assigned a
pseudorandom hard-coded value. The pseudorandomness of the hard-coded value is based on its entropy and the probability to be human-readable. The
randomness sensibility can be adjusted if needed. Lower values will detect less random values, raising potentially more false positives.

## Resources

- OWASP - [Top 10 2021 Category A7 - Identification and
  Authentication Failures](https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/)

  - OWASP - [Top 10 2017 Category A2 - Broken
  Authentication](https://owasp.org/www-project-top-ten/2017/A2_2017-Broken_Authentication)

  - CWE - [CWE-798 - Use of Hard-coded Credentials](https://cwe.mitre.org/data/definitions/798)

  - MSC - [MSC03-J - Never hard code sensitive information](https://wiki.sei.cmu.edu/confluence/x/OjdGBQ)

  - AWS Secrets Manager - [Code
  Examples](https://github.com/awsdocs/aws-doc-sdk-examples/tree/main/python/example_code/secretsmanager)

  - Azure Key Vault - [Quickstart](https://learn.microsoft.com/en-us/azure/key-vault/secrets/quick-create-python?tabs=azure-cli)

## How To Fix

Secrets should be stored in a configuration file that is not committed to the code repository, in a database, or managed by your cloud provider’s
secrets management service. If a secret is exposed in the source code, it must be rotated immediately.

### Code Examples

#### Noncompliant code example

```

import requests

API_KEY = "1234567890abcdef"  # Hard-coded secret (bad practice)

def send_api_request(data):
    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }
    return requests.post("https://api.example.com", headers=headers, data=data)

```

#### Compliant solution

Using [AWS Secrets
Manager](https://github.com/awsdocs/aws-doc-sdk-examples/blob/main/python/example_code/secretsmanager/scenario_get_secret.py):

```

import boto3
import logging

SECRET_NAME = "MY_API_KEY"

client = boto3.client("secretsmanager")
secret = client.get_secret_value(SecretId=SECRET_NAME)

def send_api_request(data):
    headers = {
        "Authorization ": f"Bearer {secret}"
    }
    return requests.post("https://api.example.com", headers=headers, data=data)

```

Using [Azure Key Vault Secret](https://learn.microsoft.com/en-us/azure/key-vault/secrets/quick-create-python?tabs=azure-cli):

```

import os
from azure.keyvault.secrets import SecretClient
from azure.identity import DefaultAzureCredential

SECRET_NAME = "MY_API_KEY"

keyVaultName = os.environ["KEY_VAULT_NAME"]
KVUri = f"https://{keyVaultName}.vault.azure.net"

credential = DefaultAzureCredential()
client = SecretClient(vault_url=KVUri, credential=credential)
secret = client.get_secret(SECRET_NAME)

def send_api_request(data):
    headers = {
        "Authorization ": f"Bearer {secret.value}"
    }
    return requests.post("https://api.example.com", headers=headers, data=data)

```

## Parameters

### `credentialWords`
Comma separated list of words identifying potential credentials
- **Type:** STRING
- **Default:** `api[_.-]?key,auth,credential,secret,token`

### `randomnessSensibility`
Allows to tune the Randomness Sensibility (from 0 to 10)
- **Type:** STRING
- **Default:** `3.0`
