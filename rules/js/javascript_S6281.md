# Allowing public ACLs or policies on a S3 bucket is security-sensitive

**Key:** `javascript:S6281`
**Type:** SECURITY_HOTSPOT
**Severity:** CRITICAL
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Tags:** `aws`, `cwe`

## How To Fix

## Recommended Secure Coding Practices

It’s recommended to configure:

- 
`blockPublicAcls` to `True` to block new attempts to set public ACLs.

- 
`ignorePublicAcls` to `True` to block existing public ACLs.

- 
`blockPublicPolicy` to `True` to block new attempts to set public policies.

- 
`restrictPublicBuckets` to `True` to restrict existing public policies.

## Sensitive Code Example

By default, when not set, the `blockPublicAccess` is fully deactivated (nothing is blocked):

```

const s3 = require('aws-cdk-lib/aws-s3');

new s3.Bucket(this, 'id', {
    bucketName: 'bucket'
}); // Sensitive

```

This `block_public_access` allows public ACL to be set:

```

const s3 = require('aws-cdk-lib/aws-s3');

new s3.Bucket(this, 'id', {
    bucketName: 'bucket',
    blockPublicAccess: new s3.BlockPublicAccess({
        blockPublicAcls         : false, // Sensitive
        blockPublicPolicy       : true,
        ignorePublicAcls        : true,
        restrictPublicBuckets   : true
    })
});

```

The attribute `BLOCK_ACLS` only blocks and ignores public ACLs:

```

const s3 = require('aws-cdk-lib/aws-s3');

new s3.Bucket(this, 'id', {
    bucketName: 'bucket',
    blockPublicAccess: s3.BlockPublicAccess.BLOCK_ACLS // Sensitive
});

```

## Compliant Solution

This `blockPublicAccess` blocks public ACLs and policies, ignores existing public ACLs and restricts existing public policies:

```

const s3 = require('aws-cdk-lib/aws-s3');

new s3.Bucket(this, 'id', {
    bucketName: 'bucket',
    blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL
});

```

A similar configuration to the one above can be obtained by setting all parameters of the `blockPublicAccess`

```

const s3 = require('aws-cdk-lib/aws-s3');

new s3.Bucket(this, 'id', {
    bucketName: 'bucket',
    blockPublicAccess: new s3.BlockPublicAccess({
        blockPublicAcls         : true,
        blockPublicPolicy       : true,
        ignorePublicAcls        : true,
        restrictPublicBuckets   : true
    })
});

```

## See

- 
[AWS Documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) - Blocking public access
to your Amazon S3 storage

- 
CWE - [CWE-284 - Improper Access Control](https://cwe.mitre.org/data/definitions/284)

- 
STIG Viewer - [Application Security and
Development: V-222620](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222620) - Application web servers must be on a separate network segment from the application and database servers.

- 
[AWS CDK version 2](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_s3.BlockPublicAccess.html) - BlockPublicAccess

## Root Cause

By default S3 buckets are private, it means that only the bucket owner can access it.

This access control can be relaxed with ACLs or policies.

To prevent permissive policies or ACLs to be set on a S3 bucket the following booleans settings can be enabled:

- 
`blockPublicAcls`: to block or not public ACLs to be set to the S3 bucket.

- 
`ignorePublicAcls`: to consider or not existing public ACLs set to the S3 bucket.

- 
`blockPublicPolicy`: to block or not public policies to be set to the S3 bucket.

- 
`restrictPublicBuckets`: to restrict or not the access to the S3 endpoints of public policies to the principals within the bucket owner
account.

The other attribute `BlockPublicAccess.BLOCK_ACLS` only turns on `blockPublicAcls` and `ignorePublicAcls`. The
public policies can still affect the S3 bucket.

However, all of those options can be enabled by setting the `blockPublicAccess` property of the S3 bucket to
`BlockPublicAccess.BLOCK_ALL`.

## Assess The Problem

## Ask Yourself Whether

- 
The S3 bucket stores sensitive data.

- 
The S3 bucket is not used to store static resources of websites (images, css …​).

- 
Many users have the permission to set ACL or policy to the S3 bucket.

- 
These settings are not already enforced to true at the account level.

There is a risk if you answered yes to any of those questions.
