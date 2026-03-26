# Using unencrypted SNS topics is security-sensitive

**Key:** `typescript:S6327`
**Type:** SECURITY_HOTSPOT
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `aws`, `cwe`

## Root Cause

Amazon Simple Notification Service (SNS) is a managed messaging service for application-to-application (A2A) and application-to-person (A2P)
communication. SNS topics allows publisher systems to fanout messages to a large number of subscriber systems. Amazon SNS allows to encrypt messages
when they are received. In the case that adversaries gain physical access to the storage medium or otherwise leak a message they are not able to
access the data.

## How To Fix

## Recommended Secure Coding Practices

It is recommended to encrypt SNS topics that contain sensitive information.

To do so, create a master key and assign the SNS topic to it. Note that this
system does not encrypt the following:

- 
Topic metadata (topic name and attributes)

- 
Message metadata (subject, message ID, timestamp, and attributes)

- 
Data protection policy

- 
Per-topic metrics

Then, make sure that any publishers have the `kms:GenerateDataKey*` and
`kms:Decrypt` permissions for the AWS KMS key.

See [AWS SNS Key Management
Documentation](https://docs.aws.amazon.com/sns/latest/dg/sns-key-management.html#sns-what-permissions-for-sse)
for more information.

## Sensitive Code Example

For [`aws_cdk.aws_sns.Topic`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_sns.Topic.html)

```

import { Topic } from 'aws-cdk-lib/aws-sns';

new Topic(this, 'exampleTopic'); // Sensitive

```

For [`aws_cdk.aws_sns.CfnTopic`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_sns.CfnTopic.html)

```

import { Topic, CfnTopic } from 'aws-cdk-lib/aws-sns';

new CfnTopic(this, 'exampleCfnTopic'); // Sensitive

```

## Compliant Solution

For [`aws_cdk.aws_sns.Topic`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_sns.Topic.html)

```

import { Topic } from 'aws-cdk-lib/aws-sns';

const encryptionKey = new Key(this, 'exampleKey', {
    enableKeyRotation: true,
});

new Topic(this, 'exampleTopic', {
    masterKey: encryptionKey
});

```

For [`aws_cdk.aws_sns.CfnTopic`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_sns.CfnTopic.html)

```

import { CfnTopic } from 'aws-cdk-lib/aws-sns';

const encryptionKey = new Key(this, 'exampleKey', {
    enableKeyRotation: true,
});

cfnTopic = new CfnTopic(this, 'exampleCfnTopic', {
    kmsMasterKeyId: encryptionKey.keyId
});

```

## See

- 
[AWS Documentation](https://docs.aws.amazon.com/sns/latest/dg/sns-server-side-encryption.html) - Encryption at rest

- 
[Encrypting messages published to Amazon SNS
with AWS KMS](https://aws.amazon.com/blogs/compute/encrypting-messages-published-to-amazon-sns-with-aws-kms/)

- 
CWE - [CWE-311 - Missing Encryption of Sensitive Data](https://cwe.mitre.org/data/definitions/311)

- 
STIG Viewer - [Application Security and
Development: V-222588](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222588) - The application must implement approved cryptographic mechanisms to prevent unauthorized modification of information at
rest.

## Assess The Problem

## Ask Yourself Whether

- 
The topic contains sensitive data that could cause harm when leaked.

- 
There are compliance requirements for the service to store data encrypted.

There is a risk if you answered yes to any of those questions.
