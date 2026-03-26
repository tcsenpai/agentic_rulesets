# AWS CloudWatch metrics namespace should not begin with `AWS/`

**Key:** `python:S7609`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `aws`

## Resources

### Documentation

  - AWS Documentation - [AWS CloudWatch
  PutMetricData API Reference](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_PutMetricData.html)

  - AWS Documentation - [CloudWatch
  Concepts - Namespaces](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#Namespace)

## How To Fix (Boto3)

Use a custom namespace that does not begin with 'AWS/' when publishing metrics with CloudWatch. Choose a meaningful namespace that reflects your
application or service name, such as 'MyApp/', 'CustomService/', or your organization name.

#### Noncompliant code example

```

import boto3

cloudwatch = boto3.client('cloudwatch')

# Publishing to AWS reserved namespace
cloudwatch.put_metric_data(
    Namespace='AWS/MyCustomService',  # Noncompliant
    MetricData=[
        {
            'MetricName': 'CustomMetric',
            'Value': 123.0
        }
    ]
)

```

#### Compliant solution

```

import boto3

cloudwatch = boto3.client('cloudwatch')

# Publishing to custom namespace
cloudwatch.put_metric_data(
    Namespace='MyApp/CustomService',  # Compliant
    MetricData=[
        {
            'MetricName': 'CustomMetric',
            'Value': 123.0
        }
    ]
)

```

## How To Fix (aiobotocore)

When using aiobotocore for asynchronous CloudWatch operations, ensure you use a custom namespace that does not start with 'AWS/' to avoid conflicts
with AWS reserved namespaces.

#### Noncompliant code example

```

import aiobotocore.session

async def publish_metrics():
    session = aiobotocore.session.get_session()
    async with session.create_client('cloudwatch') as client:
        await client.put_metric_data(
            Namespace='AWS/Lambda/Custom',  # Noncompliant
            MetricData=[
                {
                    'MetricName': 'ProcessingTime',
                    'Value': 45.2
                }
            ]
        )

```

#### Compliant solution

```

import aiobotocore.session

async def publish_metrics():
    session = aiobotocore.session.get_session()
    async with session.create_client('cloudwatch') as client:
        await client.put_metric_data(
            Namespace='MyLambda/Custom',  # Compliant
            MetricData=[
                {
                    'MetricName': 'ProcessingTime',
                    'Value': 45.2
                }
            ]
        )

```

## Root Cause

AWS CloudWatch has reserved namespaces that begin with 'AWS/' for its own internal services and metrics. These namespaces are used by AWS to
publish official service metrics such as EC2 instance metrics, Lambda function metrics, S3 bucket metrics, and others. When you attempt to publish
custom metrics using a namespace that begins with 'AWS/', you are essentially trying to use a reserved namespace that conflicts with AWS’s own metric
publishing system.

### What is the potential impact?

Using AWS service namespaces can lead to metric publishing failures, data corruption, or unexpected behavior in CloudWatch dashboards. It may also
cause confusion between your custom metrics and official AWS service metrics, making monitoring and troubleshooting more difficult. Additionally, AWS
may reject such metric publications, or they may interfere with existing service metrics.

## Introduction

This rule raises an issue when AWS CloudWatch `put_metric_data` namespace begins with `AWS/`
