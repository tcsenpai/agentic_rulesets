# S3 operations should verify bucket ownership using ExpectedBucketOwner parameter

**Key:** `python:S7608`
**Type:** VULNERABILITY
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: HIGH

**Tags:** `aws`, `s3`

## Root Cause

When working with S3 buckets in AWS applications, it’s essential to verify that you’re accessing the correct bucket owned by the expected AWS
account. Without proper bucket owner verification, applications may inadvertently interact with unintended S3 buckets due to configuration errors,
naming conflicts, or security misconfigurations. This is particularly critical in multi-account AWS environments where bucket names might be similar
across different accounts, or when bucket names are dynamically constructed based on configuration values. The `ExpectedBucketOwner`
parameter provides a safety mechanism that ensures operations only proceed when the bucket is owned by the specified AWS account ID.

### What is the potential impact?

Failing to verify bucket ownership exposes systems to security threats. Applications may process data in unintended locations, including test
environments or malicious buckets.

Data integrity suffers when operations target wrong buckets. Sensitive information could be exposed or corrupted without proper verification.

## How To Fix (Boto3)

Add the `ExpectedBucketOwner` parameter to your S3 operations to verify the bucket owner before performing any operations. This
parameter should contain the AWS account ID that owns the bucket you expect to access.

#### Noncompliant code example

```

import boto3

s3_client = boto3.client('s3')

def lambda_handler(event, context):
    bucket_name = 'my-production-bucket'

    response = s3_client.get_object(  # Noncompliant
        Bucket=bucket_name,
        Key='data.json'
    )

```

#### Compliant solution

```

import boto3

s3_client = boto3.client('s3')

def lambda_handler(event, context):
    bucket_name = 'my-production-bucket'
    expected_owner = '123456789012'

    response = s3_client.get_object(
        Bucket=bucket_name,
        Key='data.json',
        ExpectedBucketOwner=expected_owner  # Compliant
    )

```

## Introduction

This rule raises an issue when S3 operations are performed without verifying bucket ownership using the `ExpectedBucketOwner`
parameter.

## Resources

### Documentation

  - boto3 Documentation - [get_object](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/s3.html#S3.Client.get_object)

  - AWS Documentation - [Verifying bucket ownership with
  bucket owner condition](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-owner-condition.html)

## How To Fix (aiobotocore)

When using aiobotocore, include the `ExpectedBucketOwner` parameter in your S3 operations to ensure bucket ownership verification.

#### Noncompliant code example

```

import aiobotocore.session

async def lambda_handler(event, context):
    async with session.create_client('s3') as s3_client:
        bucket_name = 'my-production-bucket'

        response = await s3_client.get_object(  # Noncompliant
            Bucket=bucket_name,
            Key='data.json'
        )

```

#### Compliant solution

```

import aiobotocore.session

session = aiobotocore.session.get_session()

async def lambda_handler(event, context):
    async with session.create_client('s3') as s3_client:
        bucket_name = 'my-production-bucket'
        expected_owner = '123456789012'

        response = await s3_client.get_object(
            Bucket=bucket_name,
            Key='data.json',
            ExpectedBucketOwner=expected_owner  # Compliant
        )

```
