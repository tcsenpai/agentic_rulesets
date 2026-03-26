# Using unencrypted RDS DB resources is security-sensitive

**Key:** `python:S6303`
**Type:** SECURITY_HOTSPOT
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Tags:** `aws`, `cwe`

## Assess The Problem

## Ask Yourself Whether

  - The database contains sensitive data that could cause harm when leaked.

  - There are compliance requirements for the service to store data encrypted.

There is a risk if you answered yes to any of those questions.

## Root Cause

Using unencrypted RDS DB resources exposes data to unauthorized access.
  

  This includes database data, logs, automatic backups, read replicas, snapshots, and cluster metadata.

This situation can occur in a variety of scenarios, such as:

  - A malicious insider working at the cloud provider gains physical access to the storage device.

  - Unknown attackers penetrate the cloud provider’s logical infrastructure and systems.

After a successful intrusion, the underlying applications are exposed to:

  - theft of intellectual property and/or personal data

  - extortion

  - denial of services and security bypasses via data corruption or deletion

AWS-managed encryption at rest reduces this risk with a simple switch.

## How To Fix

## Recommended Secure Coding Practices

It is recommended to enable encryption at rest on any RDS DB resource, regardless of the engine.
  

  In any case, no further maintenance is required as encryption at rest is fully managed by AWS.

## Sensitive Code Example

For [aws_cdk.aws_rds.DatabaseCluster](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_rds.DatabaseCluster.html) and [aws_cdk.aws_rds.DatabaseInstance](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_rds.DatabaseInstance.html):

```

from aws_cdk import (
    aws_rds as rds
)

class DatabaseStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        rds.DatabaseCluster( # Sensitive, unencrypted by default
            self,
            "example"
        )

```

For [aws_cdk.aws_rds.CfnDBCluster](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_rds.CfnDBCluster.html) and [aws_cdk.aws_rds.CfnDBInstance](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_rds.CfnDBInstance.html):

```

from aws_cdk import (
    aws_rds as rds
)

class DatabaseStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        rds.CfnDBCluster( # Sensitive, unencrypted by default
            self,
            "example"
        )

```

## Compliant Solution

For [aws_cdk.aws_rds.DatabaseCluster](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_rds.DatabaseCluster.html) and [aws_cdk.aws_rds.DatabaseInstance](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_rds.DatabaseInstance.html):

```

from aws_cdk import (
    aws_rds as rds
)

class DatabaseStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        rds.DatabaseCluster(
            self,
            "example",
            storage_encrypted=True
        )

```

For [aws_cdk.aws_rds.CfnDBCluster](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_rds.CfnDBCluster.html) and [aws_cdk.aws_rds.CfnDBInstance](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_rds.CfnDBInstance.html):

```

from aws_cdk import (
    aws_rds as rds
)

class DatabaseStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        rds.CfnDBCluster(
            self,
            "example",
            storage_encrypted=True
        )

```

## See

  - [AWS Documentation](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html) - Encrypting Amazon RDS
  resources

  - CWE - [CWE-311 - Missing Encryption of Sensitive Data](https://cwe.mitre.org/data/definitions/311)

  - STIG Viewer - [Application Security and
  Development: V-222588](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222588) - The application must implement approved cryptographic mechanisms to prevent unauthorized modification of information at
  rest.
