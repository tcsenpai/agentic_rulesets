# Creating public APIs is security-sensitive

**Key:** `javascript:S6333`
**Type:** SECURITY_HOTSPOT
**Severity:** BLOCKER
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Tags:** `aws`, `cwe`

## Root Cause

Creating APIs without authentication unnecessarily increases the attack surface on
the target infrastructure.

Unless another authentication method is used, attackers have the
opportunity to attempt attacks against the underlying API.

This means attacks both on the functionality provided by the API and its
infrastructure.

## Assess The Problem

## Ask Yourself Whether

- 
The underlying API exposes all of its contents to any anonymous Internet user.

There is a risk if you answered yes to this question.

## How To Fix

## Recommended Secure Coding Practices

In general, prefer limiting API access to a specific set of people or entities.

AWS provides multiple methods to do so:

- 
`AWS_IAM`, to use standard AWS IAM roles and policies.

- 
`COGNITO_USER_POOLS`, to use customizable OpenID Connect (OIDC) identity providers (IdP).

- 
`CUSTOM`, to use an AWS-independant OIDC provider, glued to the infrastructure with a Lambda authorizer.

## Sensitive Code Example

For [aws-cdk-lib.aws_apigateway.Resource](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_apigateway.Resource.html):

```

import {aws_apigateway as apigateway} from "aws-cdk-lib"

const resource = api.root.addResource("example")
resource.addMethod(
    "GET",
    new apigateway.HttpIntegration("https://example.org"),
    {
        authorizationType: apigateway.AuthorizationType.NONE // Sensitive
    }
)

```

For [aws-cdk-lib.aws_apigatewayv2.CfnRoute](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_apigatewayv2.CfnRoute.html):

```

import {aws_apigatewayv2 as apigateway} from "aws-cdk-lib"

new apigateway.CfnRoute(this, "no-auth", {
    apiId: api.ref,
    routeKey: "GET /no-auth",
    authorizationType: "NONE", // Sensitive
    target: exampleIntegration
})

```

## Compliant Solution

For [aws-cdk-lib.aws_apigateway.Resource](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_apigateway.Resource.html):

```

import {aws_apigateway as apigateway} from "aws-cdk-lib"

const resource = api.root.addResource("example",{
    defaultMethodOptions:{
        authorizationType: apigateway.AuthorizationType.IAM
    }
})
resource.addMethod(
    "POST",
    new apigateway.HttpIntegration("https://example.org"),
    {
        authorizationType: apigateway.AuthorizationType.IAM
    }
)
resource.addMethod(  // authorizationType is inherited from the Resource's configured defaultMethodOptions
    "GET"
)

```

For [aws-cdk-lib.aws_apigatewayv2.CfnRoute](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_apigatewayv2.CfnRoute.html):

```

import {aws_apigatewayv2 as apigateway} from "aws-cdk-lib"

new apigateway.CfnRoute(this, "auth", {
    apiId: api.ref,
    routeKey: "POST /auth",
    authorizationType: "AWS_IAM",
    target: exampleIntegration
})

```

## See

- 
[AWS Documentation](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-control-access-to-api.html) - Controlling and
managing access to a REST API in API Gateway

- 
CWE - [CWE-284 - Improper Access Control](https://cwe.mitre.org/data/definitions/284)

- 
STIG Viewer - [Application Security and
Development: V-222620](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222620) - Application web servers must be on a separate network segment from the application and database servers.
