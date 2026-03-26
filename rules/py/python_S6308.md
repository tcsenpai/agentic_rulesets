# Using unencrypted OpenSearch domains is security-sensitive

**Key:** `python:S6308`
**Type:** SECURITY_HOTSPOT
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Tags:** `aws`, `cwe`

## Assess The Problem

## Ask Yourself Whether

  - The database contains sensitive data that could cause harm when leaked.

  - There are compliance requirements for the service to store data encrypted.

There is a risk if you answered yes to any of those questions.

## How To Fix

## Recommended Secure Coding Practices

It is recommended to encrypt OpenSearch domains that contain sensitive information.

OpenSearch handles encryption and decryption transparently, so no further modifications to the application are necessary.

## Sensitive Code Example

For [aws_cdk.aws_opensearchservice.Domain](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_opensearchservice/Domain.html):

```

from aws_cdk.aws_opensearchservice import Domain, EngineVersion

class DomainStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        Domain(self, "Sensitive",
            version=EngineVersion.OPENSEARCH_1_3
        ) # Sensitive, encryption is disabled by default

```

For [aws_cdk.aws_opensearchservice.CfnDomain](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_opensearchservice/CfnDomain.html):

```

from aws_cdk.aws_opensearchservice import CfnDomain

class CfnDomainStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        CfnDomain(self, "Sensitive") # Sensitive, encryption is disabled by default

```

## Compliant Solution

For [aws_cdk.aws_opensearchservice.Domain](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_opensearchservice/Domain.html):

```

from aws_cdk.aws_opensearchservice import Domain, EncryptionAtRestOptions, EngineVersion

class DomainStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        Domain(self, "Compliant",
            version=EngineVersion.OPENSEARCH_1_3,
            encryption_at_rest=EncryptionAtRestOptions(
                enabled=True
            )
        )

```

For [aws_cdk.aws_opensearchservice.CfnDomain](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_opensearchservice/CfnDomain.html):

```

from aws_cdk.aws_opensearchservice import CfnDomain

class CfnDomainStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        CfnDomain(self, "Compliant",
            encryption_at_rest_options=CfnDomain.EncryptionAtRestOptionsProperty(
                enabled=True
            )
        )

```

## See

  - [AWS Documentation](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/encryption-at-rest.html) - Encryption of
  data at rest for Amazon OpenSearch Service

  - CWE - [CWE-311 - Missing Encryption of Sensitive Data](https://cwe.mitre.org/data/definitions/311)

  - STIG Viewer - [Application Security and
  Development: V-222588](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222588) - The application must implement approved cryptographic mechanisms to prevent unauthorized modification of information at
  rest.

## Root Cause

Amazon OpenSearch Service is a managed service to host OpenSearch instances. It replaces Elasticsearch Service, which has been deprecated.

To harden domain (cluster) data in case of unauthorized access, OpenSearch provides data-at-rest encryption if the engine is OpenSearch (any
version), or Elasticsearch with a version of 5.1 or above. Enabling encryption at rest will help protect:

  - indices

  - logs

  - swap files

  - data in the application directory

  - automated snapshots

Thus, adversaries cannot access the data if they gain physical access to the storage medium.
