# Using unencrypted EFS file systems is security-sensitive

**Key:** `typescript:S6332`
**Type:** SECURITY_HOTSPOT
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `aws`, `cwe`

## Root Cause

Amazon Elastic File System (EFS) is a serverless file system that does not require provisioning or managing storage. Stored files can be
automatically encrypted by the service. In the case that adversaries gain physical access to the storage medium or otherwise leak a message they are
not able to access the data.

## Assess The Problem

## Ask Yourself Whether

- 
The file system contains sensitive data that could cause harm when leaked.

- 
There are compliance requirements for the service to store data encrypted.

There is a risk if you answered yes to any of those questions.

## How To Fix

## Recommended Secure Coding Practices

It’s recommended to encrypt EFS file systems that contain sensitive information. Encryption and decryption are handled transparently by EFS,
so no further modifications to the application are necessary.

## Sensitive Code Example

For [`aws_cdk.aws_efs.FileSystem`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_efs.FileSystem.html)

```

import { FileSystem } from 'aws-cdk-lib/aws-efs';

new FileSystem(this, 'unencrypted-explicit', {
    vpc: new Vpc(this, 'VPC'),
    encrypted: false // Sensitive
});

```

For [`aws_cdk.aws_efs.CfnFileSystem`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_efs.CfnFileSystem.html)

```

import { CfnFileSystem } from 'aws-cdk-lib/aws-efs';

new CfnFileSystem(this, 'unencrypted-implicit-cfn', {
}); // Sensitive as encryption is disabled by default

```

## Compliant Solution

For [`aws_cdk.aws_efs.FileSystem`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_efs.FileSystem.html)

```

import { FileSystem } from 'aws-cdk-lib/aws-efs';

new FileSystem(this, 'encrypted-explicit', {
    vpc: new Vpc(this, 'VPC'),
    encrypted: true
});

```

For [`aws_cdk.aws_efs.CfnFileSystem`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_efs.CfnFileSystem.html)

```

import { CfnFileSystem } from 'aws-cdk-lib/aws-efs';

new CfnFileSystem(this, 'encrypted-explicit-cfn', {
    encrypted: true
});

```

## See

- 
[AWS Documentation](https://docs.aws.amazon.com/efs/latest/ug/encryption.html) - Data encryption in Amazon EFS

- 
CWE - [CWE-311 - Missing Encryption of Sensitive Data](https://cwe.mitre.org/data/definitions/311)
