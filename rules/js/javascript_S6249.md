# Authorizing HTTP communications with S3 buckets is security-sensitive

**Key:** `javascript:S6249`
**Type:** SECURITY_HOTSPOT
**Severity:** CRITICAL
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Tags:** `aws`, `cwe`

## Assess The Problem

## Ask Yourself Whether

- 
The S3 bucket stores sensitive information.

- 
The infrastructure has to comply with AWS Foundational Security Best Practices standard.

There is a risk if you answered yes to any of those questions.

## Root Cause

By default, S3 buckets can be accessed through HTTP and HTTPs protocols.

As HTTP is a clear-text protocol, it lacks the encryption of transported data, as well as the capability to build an authenticated connection. It
means that a malicious actor who is able to intercept traffic from the network can read, modify or corrupt the transported content.

## How To Fix

## Recommended Secure Coding Practices

It’s recommended to enforce HTTPS only access by setting `enforceSSL` property to `true`

## Sensitive Code Example

S3 bucket objects access through TLS is not enforced by default:

```

const s3 = require('aws-cdk-lib/aws-s3');

const bucket = new s3.Bucket(this, 'example'); // Sensitive

```

## Compliant Solution

```

const s3 = require('aws-cdk-lib/aws-s3');

const bucket = new s3.Bucket(this, 'example', {
    bucketName: 'example',
    versioned: true,
    publicReadAccess: false,
    enforceSSL: true
});

```

## See

- 
[AWS documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html#transit) - Enforce encryption of
data in transit

- 
[AWS Foundational Security Best
Practices controls](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-standards-fsbp-controls.html#fsbp-s3-5) - S3 buckets should require requests to use Secure Socket Layer

- 
CWE - [CWE-319 - Cleartext Transmission of Sensitive Information](https://cwe.mitre.org/data/definitions/319)

- 
[AWS CDK version 2](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_s3.Bucket.html) - Bucket
