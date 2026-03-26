# Lambdas should not invoke other lambdas synchronously

**Key:** `python:S6246`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `aws`

## Root Cause

Invoking other Lambdas synchronously from a Lambda is a scalability anti-pattern. Lambdas have a maximum execution time before they timeout (15
minutes as of June 2025). Having to wait for another Lambda to finish its execution could lead to a timeout.

A better solution is to generate events that can be consumed asynchronously by other Lambdas.

### Noncompliant code example

```

import boto3

client = boto3.client('lambda')

def lambda_handler(event, context):
    response = client.invoke(
      FunctionName='target-lambda-function-name',
      InvocationType='RequestResponse' # Noncompliant `RequestResponse` InvocationType means that the lambda call is synchronous
      Payload=json.dumps(event)
    )

    return response['Payload'].read()

```

### Compliant code example

```

import boto3

client = boto3.client('lambda')

def lambda_handler(event, context):

    response = client.invoke(
      FunctionName='target-lambda-function-name',
      InvocationType='Event' # Compliant `Event` InvocationType means that the lambda call is asynchronous
      Payload=json.dumps(event)
    )

    return response['Payload'].read()

```

## How To Fix (Boto3)

Using the `client.invoke()` function, the parameter `InvocationType` should be set to `Event` to invoke the
function asynchronously by sending events.

## Introduction

This rule reports an issue when a lambda invokes another lambda synchronously.

## Resources

- AWS docs - [Best practices for working with AWS Lambda
  functions](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html)

  - AWS docs - [Understanding the Lambda execution environment
  lifecycle](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html)

  - boto3 - [client.invoke()](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/lambda/client/invoke.html)
