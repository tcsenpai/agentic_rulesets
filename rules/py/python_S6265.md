# Granting access to S3 buckets to all or authenticated users is security-sensitive

**Key:** `python:S6265`
**Type:** SECURITY_HOTSPOT
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Tags:** `aws`, `cwe`

## Root Cause

Predefined permissions, also known as [canned ACLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html#canned-acl),
are an easy way to grant large privileges to predefined groups or users.

The following canned ACLs are security-sensitive:

  - `PUBLIC_READ`, `PUBLIC_READ_WRITE` grant respectively "read" and "read and write" privileges to everyone in the world
  (`AllUsers` group).

  - `AUTHENTICATED_READ` grants "read" privilege to all authenticated users (`AuthenticatedUsers` group).

## How To Fix

## Recommended Secure Coding Practices

It’s recommended to implement the least privilege policy, i.e., to grant necessary permissions only to users for their required tasks. In the
context of canned ACL, set it to `PRIVATE` (the default one), and if needed more granularity then use an appropriate S3 policy.

## Sensitive Code Example

All users (ie: anyone in the world authenticated or not) have read and write permissions with the `PUBLIC_READ_WRITE` access
control:

```

bucket = s3.Bucket(self, "bucket",
    access_control=s3.BucketAccessControl.PUBLIC_READ_WRITE     # Sensitive
)

s3deploy.BucketDeployment(self, "DeployWebsite",
    access_control=s3.BucketAccessControl.PUBLIC_READ_WRITE     # Sensitive
)

```

## Compliant Solution

With the `PRIVATE` access control (default), only the bucket owner has the read/write permissions on the buckets and its ACL.

```

bucket = s3.Bucket(self, "bucket",
    access_control=s3.BucketAccessControl.PRIVATE       # Compliant
)

# Another example
s3deploy.BucketDeployment(self, "DeployWebsite",
    access_control=s3.BucketAccessControl.PRIVATE       # Compliant
)

```

## See

  - [AWS Documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html#canned-acl) - Access control list (ACL)
  overview (canned ACLs)

  - [AWS Documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/walkthrough1.html) - Controlling access to a bucket with
  user policies

  - CWE - [CWE-732 - Incorrect Permission Assignment for Critical Resource](https://cwe.mitre.org/data/definitions/732)

  - CWE - [CWE-284 - Improper Access Control](https://cwe.mitre.org/data/definitions/284)

  - [AWS CDK version 2](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_s3.Bucket.html) - Class Bucket (construct)

## Assess The Problem

## Ask Yourself Whether

  - The S3 bucket stores sensitive data.

  - The S3 bucket is not used to store static resources of websites (images, css …​).

There is a risk if you answered yes to any of those questions.
