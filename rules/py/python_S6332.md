# Using unencrypted EFS file systems is security-sensitive

**Key:** `python:S6332`
**Type:** SECURITY_HOTSPOT
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Tags:** `aws`, `cwe`

## Root Cause

Amazon Elastic File System (EFS) is a serverless file system that does not require provisioning or managing storage. Stored files can be
automatically encrypted by the service. In the case that adversaries gain physical access to the storage medium or otherwise leak a message they are
not able to access the data.

## Assess The Problem

## Ask Yourself Whether

  - The file system contains sensitive data that could cause harm when leaked.

  - There are compliance requirements for the service to store data encrypted.

There is a risk if you answered yes to any of those questions.

## How To Fix

## Recommended Secure Coding Practices

It’s recommended to encrypt EFS file systems that contain sensitive information. Encryption and decryption are handled transparently by EFS, so no
further modifications to the application are necessary.

## Sensitive Code Example

For [aws_cdk.aws_efs.FileSystem](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_efs.FileSystem.html) and [aws_cdk.aws_efs.CfnFileSystem](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_efs.CfnFileSystem.html):

```

from aws_cdk import (
    aws_efs as efs
)

efs.FileSystem(
    self,
    "example",
    encrypted=False  # Sensitive
)

```

## Compliant Solution

For [aws_cdk.aws_efs.FileSystem](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_efs.FileSystem.html) and [aws_cdk.aws_efs.CfnFileSystem](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_efs.CfnFileSystem.html):

```

from aws_cdk import (
    aws_efs as efs
)

efs.FileSystem(
    self,
    "example",
    encrypted=True
)

```

## See

  - [AWS Documentation](https://docs.aws.amazon.com/efs/latest/ug/encryption.html) - Data encryption in Amazon EFS

  - CWE - [CWE-311 - Missing Encryption of Sensitive Data](https://cwe.mitre.org/data/definitions/311)
