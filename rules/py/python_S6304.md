# Policies granting access to all resources of an account are security-sensitive

**Key:** `python:S6304`
**Type:** SECURITY_HOTSPOT
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Tags:** `aws`, `cwe`

## Assess The Problem

## Ask Yourself Whether

The AWS account has more than one resource with different levels of sensitivity.

A risk exists if you answered yes to this question.

## Root Cause

A policy that allows identities to access all resources in an AWS account may violate [the principle of least privilege](https://en.wikipedia.org/wiki/Principle_of_least_privilege). Suppose an identity has permission to access
all resources even though it only requires access to some non-sensitive ones. In this case, unauthorized access and disclosure of sensitive
information will occur.

## How To Fix

## Recommended Secure Coding Practices

It’s recommended to apply the least privilege principle, i.e., by only granting access to necessary resources. A good practice to achieve this is
to organize or [tag](https://aws.amazon.com/blogs/security/simplify-granting-access-to-your-aws-resources-by-using-tags-on-aws-iam-users-and-roles/)
resources depending on the sensitivity level of data they store or process. Therefore, managing a secure access control is less prone to errors.

## Sensitive Code Example

The wildcard `"*"` is specified as the resource for this `PolicyStatement`. This grants the update permission for all
policies of the account:

```

from aws_cdk.aws_iam import Effect, PolicyDocument, PolicyStatement

PolicyDocument(
    statements=[
        PolicyStatement(
            effect=Effect.ALLOW,
            actions="iam:CreatePolicyVersion",
            resources=["*"] # Sensitive
        )
    ]
)

```

## Compliant Solution

Restrict the update permission to the appropriate subset of policies:

```

from aws_cdk import Aws
from aws_cdk.aws_iam import Effect, PolicyDocument, PolicyStatement

PolicyDocument(
    statements=[
        PolicyStatement(
            effect=Effect.ALLOW,
            actions="iam:CreatePolicyVersion",
            resources=[f"arn:aws:iam::{Aws.ACCOUNT_ID}:policy/team1/*"]
        )
    ]
)

```

## Exceptions

  - Should not be raised on key policies (when AWS KMS actions are used.)

  - Should not be raised on policies not using any resources (if and only if all actions in the policy never require resources.)

## See

  - [AWS Documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#grant-least-privilege) - Grant least
  privilege

  - CWE - [CWE-732 - Incorrect Permission Assignment for Critical Resource](https://cwe.mitre.org/data/definitions/732)

  - CWE - [CWE-284 - Improper Access Control](https://cwe.mitre.org/data/definitions/284)
