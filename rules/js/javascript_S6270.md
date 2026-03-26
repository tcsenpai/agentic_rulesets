# Policies authorizing public access to resources are security-sensitive

**Key:** `javascript:S6270`
**Type:** SECURITY_HOTSPOT
**Severity:** BLOCKER
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Tags:** `aws`, `cwe`

## How To Fix

## Recommended Secure Coding Practices

It’s recommended to implement the least privilege principle, i.e. to grant necessary permissions only to users for their required tasks. In
the context of resource-based policies, list the principals that need the access and grant to them only the required privileges.

## Sensitive Code Example

This policy allows all users, including anonymous ones, to access an S3 bucket:

```

import { aws_iam as iam } from 'aws-cdk-lib'
import { aws_s3 as s3 } from 'aws-cdk-lib'

const bucket = new s3.Bucket(this, "ExampleBucket")

bucket.addToResourcePolicy(new iam.PolicyStatement({
    effect: iam.Effect.ALLOW,
    actions: ["s3:*"],
    resources: [bucket.arnForObjects("*")],
    principals: [new iam.AnyPrincipal()] // Sensitive
}))

```

## Compliant Solution

This policy allows only the authorized users:

```

import { aws_iam as iam } from 'aws-cdk-lib'
import { aws_s3 as s3 } from 'aws-cdk-lib'

const bucket = new s3.Bucket(this, "ExampleBucket")

bucket.addToResourcePolicy(new iam.PolicyStatement({
    effect: iam.Effect.ALLOW,
    actions: ["s3:*"],
    resources: [bucket.arnForObjects("*")],
    principals: [new iam.AccountRootPrincipal()]
}))

```

## See

- 
[AWS Documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#grant-least-privilege) - Grant least privilege

- 
CWE - [CWE-732 - Incorrect Permission Assignment for Critical Resource](https://cwe.mitre.org/data/definitions/732)

- 
CWE - [CWE-284 - Improper Access Control](https://cwe.mitre.org/data/definitions/284)

- 
STIG Viewer - [Application Security and
Development: V-222620](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222620) - Application web servers must be on a separate network segment from the application and database servers.

## Root Cause

Resource-based policies granting access to all users can lead to information leakage.

## Assess The Problem

## Ask Yourself Whether

- 
The AWS resource stores or processes sensitive data.

- 
The AWS resource is designed to be private.

There is a risk if you answered yes to any of those questions.
