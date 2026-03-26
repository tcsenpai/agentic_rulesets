# Policies granting all privileges are security-sensitive

**Key:** `typescript:S6302`
**Type:** SECURITY_HOTSPOT
**Severity:** BLOCKER
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `aws`, `cwe`

## Assess The Problem

## Ask Yourself Whether

Identities obtaining all the permissions:

- 
only require a subset of these permissions to perform the intended function.

- 
have monitored activity showing that only a subset of these permissions is actually used.

There is a risk if you answered yes to any of those questions.

## How To Fix

## Recommended Secure Coding Practices

It’s recommended to apply the least privilege principle, i.e. by only granting the necessary permissions to identities. A good practice is to
start with the very minimum set of permissions and to refine the policy over time. In order to fix overly permissive policies already deployed in
production, a strategy could be to review the monitored activity in order to reduce the set of permissions to those most used.

## Sensitive Code Example

A customer-managed policy that grants all permissions by using the wildcard (*) in the `Action` property:

```

import { aws_iam as iam } from 'aws-cdk-lib'

new iam.PolicyStatement({
    effect: iam.Effect.ALLOW,
    actions: ["*"], // Sensitive
    resources: ["arn:aws:iam:::user/*"],
})

```

## Compliant Solution

A customer-managed policy that grants only the required permissions:

```

import { aws_iam as iam } from 'aws-cdk-lib'

new iam.PolicyStatement({
    effect: iam.Effect.ALLOW,
    actions: ["iam:GetAccountSummary"],
    resources: ["arn:aws:iam:::user/*"],
})

```

## See

- 
[AWS Documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#grant-least-privilege) - Grant least privilege

- 
[Google Cloud Documentation](https://cloud.google.com/iam/docs/understanding-roles) - Understanding roles

- 
CWE - [CWE-732 - Incorrect Permission Assignment for Critical Resource](https://cwe.mitre.org/data/definitions/732)

- 
CWE - [CWE-284 - Improper Access Control](https://cwe.mitre.org/data/definitions/284)

## Root Cause

A policy that grants all permissions may indicate an improper access control, which violates [the principle of least privilege](https://en.wikipedia.org/wiki/Principle_of_least_privilege). Suppose an identity is granted full
permissions to a resource even though it only requires read permission to work as expected. In this case, an unintentional overwriting of resources
may occur and therefore result in loss of information.
