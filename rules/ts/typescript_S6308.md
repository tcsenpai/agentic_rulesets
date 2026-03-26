# Using unencrypted Opensearch domains is security-sensitive

**Key:** `typescript:S6308`
**Type:** SECURITY_HOTSPOT
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `aws`, `cwe`

## How To Fix

## Recommended Secure Coding Practices

It is recommended to encrypt OpenSearch domains that contain sensitive information.

OpenSearch handles encryption and decryption transparently, so no
further modifications to the application are necessary.

## Sensitive Code Example

For [aws-cdk-lib.aws_opensearchservice.Domain](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_opensearchservice.Domain.html):

```

import { aws_opensearchservice as opensearchservice } from 'aws-cdk-lib';

const exampleDomain = new opensearchservice.Domain(this, 'ExampleDomain', {
  version: EngineVersion.OPENSEARCH_1_3,
}); // Sensitive, encryption must be explicitly enabled

```

For [aws-cdk-lib.aws_opensearchservice.CfnDomain](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_opensearchservice.CfnDomain.html):

```

import { aws_opensearchservice as opensearchservice } from 'aws-cdk-lib';

const exampleCfnDomain = new opensearchservice.CfnDomain(this, 'ExampleCfnDomain', {
  engineVersion: 'OpenSearch_1.3',
}); // Sensitive, encryption must be explicitly enabled

```

## Compliant Solution

For [aws-cdk-lib.aws_opensearchservice.Domain](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_opensearchservice.Domain.html):

```

import { aws_opensearchservice as opensearchservice } from 'aws-cdk-lib';

const exampleDomain = new opensearchservice.Domain(this, 'ExampleDomain', {
  version: EngineVersion.OPENSEARCH_1_3,
  encryptionAtRest: {
    enabled: true,
  },
});

```

For [aws-cdk-lib.aws_opensearchservice.CfnDomain](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_opensearchservice.CfnDomain.html):

```

import { aws_opensearchservice as opensearchservice } from 'aws-cdk-lib';

const exampleCfnDomain = new opensearchservice.CfnDomain(this, 'ExampleCfnDomain', {
  engineVersion: 'OpenSearch_1.3',
  encryptionAtRestOptions: {
    enabled: true,
  },
});

```

## See

- 
[AWS Documentation](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/encryption-at-rest.html) - Encryption of data at
rest for Amazon OpenSearch Service

- 
CWE - [CWE-311 - Missing Encryption of Sensitive Data](https://cwe.mitre.org/data/definitions/311)

- 
STIG Viewer - [Application Security and
Development: V-222588](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222588) - The application must implement approved cryptographic mechanisms to prevent unauthorized modification of information at
rest.

## Root Cause

Amazon OpenSearch Service is a managed service to host OpenSearch instances. It
replaces Elasticsearch Service, which has been deprecated.

To harden domain (cluster) data in case of unauthorized access, OpenSearch
provides data-at-rest encryption if the engine is OpenSearch (any version), or
Elasticsearch with a version of 5.1 or above. Enabling encryption at rest will
help protect:

- 
indices

- 
logs

- 
swap files

- 
data in the application directory

- 
automated snapshots

Thus, adversaries cannot access the data if they gain physical access to the storage medium.

## Assess The Problem

## Ask Yourself Whether

- 
The database contains sensitive data that could cause harm when leaked.

- 
There are compliance requirements for the service to store data encrypted.

There is a risk if you answered yes to any of those questions.
