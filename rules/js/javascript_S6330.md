# Using unencrypted SQS queues is security-sensitive

**Key:** `javascript:S6330`
**Type:** SECURITY_HOTSPOT
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Tags:** `aws`, `cwe`

## Assess The Problem

## Ask Yourself Whether

- 
The queue contains sensitive data that could cause harm when leaked.

- 
There are compliance requirements for the service to store data encrypted.

There is a risk if you answered yes to any of those questions.

## Root Cause

Amazon Simple Queue Service (SQS) is a managed message queuing service for application-to-application (A2A) communication. Amazon SQS can store
messages encrypted as soon as they are received. In the case that adversaries gain physical access to the storage medium or otherwise leak a message
from the file system, for example through a vulnerability in the service, they are not able to access the data.

## How To Fix

## Recommended Secure Coding Practices

It’s recommended to encrypt SQS queues that contain sensitive information. Encryption and decryption are handled transparently by SQS, so no
further modifications to the application are necessary.

## Sensitive Code Example

For [`aws-cdk-lib.aws-sqs.Queue`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_sqs.Queue.html)

```

import { Queue } from 'aws-cdk-lib/aws-sqs';

new Queue(this, 'example', {
    encryption: QueueEncryption.UNENCRYPTED // Sensitive
});

```

For [`aws-cdk-lib.aws-sqs.CfnQueue`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_sqs.CfnQueue.html)

```

import { CfnQueue } from 'aws-cdk-lib/aws-sqs';

new CfnQueue(this, 'example', {
    sqsManagedSseEnabled: false // Sensitive
});

```

## Compliant Solution

For [`aws-cdk-lib.aws-sqs.Queue`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_sqs.Queue.html)

```

import { Queue } from 'aws-cdk-lib/aws-sqs';

new Queue(this, 'example', {
    encryption: QueueEncryption.SQS_MANAGED
});

```

For [`aws-cdk-lib.aws-sqs.CfnQueue`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_sqs.CfnQueue.html)

```

import { CfnQueue } from 'aws-cdk-lib/aws-sqs';

new CfnQueue(this, 'example', {
    sqsManagedSseEnabled: true
});

```

## See

- 
[AWS Documentation](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html) -
Encryption at rest

- 
CWE - [CWE-311 - Missing Encryption of Sensitive Data](https://cwe.mitre.org/data/definitions/311)

- 
STIG Viewer - [Application Security and
Development: V-222588](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222588) - The application must implement approved cryptographic mechanisms to prevent unauthorized modification of information at
rest.
