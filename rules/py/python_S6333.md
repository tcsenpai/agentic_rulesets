# Creating public APIs is security-sensitive

**Key:** `python:S6333`
**Type:** SECURITY_HOTSPOT
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Tags:** `aws`, `cwe`

## Assess The Problem

## Ask Yourself Whether

  - The underlying API exposes all of its contents to any anonymous Internet user.

There is a risk if you answered yes to this question.

## Root Cause

Creating APIs without authentication unnecessarily increases the attack surface on the target infrastructure.

Unless another authentication method is used, attackers have the opportunity to attempt attacks against the underlying API.
  

  This means attacks both on the functionality provided by the API and its infrastructure.

## How To Fix

## Recommended Secure Coding Practices

In general, prefer limiting API access to a specific set of people or entities.

AWS provides multiple methods to do so:

  - `AWS_IAM`, to use standard AWS IAM roles and policies.

  - `COGNITO_USER_POOLS`, to use customizable OpenID Connect (OIDC) identity providers (IdP).

  - `CUSTOM`, to use an AWS-independant OIDC provider, glued to the infrastructure with a Lambda authorizer.

## Sensitive Code Example

For [aws_cdk.aws_apigateway.Resource](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_apigateway/Resource.html):

```

from aws_cdk import (
    aws_apigateway as apigateway
)

resource = api.root.add_resource("example")
resource.add_method(
    "GET",
    authorization_type=apigateway.AuthorizationType.NONE  # Sensitive
)

```

For [aws_cdk.aws_apigatewayv2.CfnRoute](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_apigatewayv2.CfnRoute.html):

```

from aws_cdk import (
    aws_apigatewayv2 as apigateway
)

apigateway.CfnRoute(
    self,
    "no-auth",
    api_id=api.ref,
    route_key="GET /test",
    authorization_type="NONE"  # Sensitive
)

```

## Compliant Solution

For [aws_cdk.aws_apigateway.Resource](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_apigateway/Resource.html):

```

from aws_cdk import (
    aws_apigateway as apigateway
)

opts = apigateway.MethodOptions(
    authorization_type=apigateway.AuthorizationType.IAM
)
resource = api.root.add_resource(
    "example",
    default_method_options=opts
)
resource.add_method(
    "POST",
    authorization_type=apigateway.AuthorizationType.IAM
)
resource.add_method(  # authorization_type is inherited from the Resource's configured default_method_options
    "POST"
)

```

For [aws_cdk.aws_apigatewayv2.CfnRoute](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_apigatewayv2.CfnRoute.html):

```

from aws_cdk import (
    aws_apigatewayv2 as apigateway
)

apigateway.CfnRoute(
    self,
    "auth",
    api_id=api.ref,
    route_key="GET /test",
    authorization_type="AWS_IAM"
)

```

## See

  - [AWS Documentation](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-control-access-to-api.html) - Controlling
  and managing access to a REST API in API Gateway

  - CWE - [CWE-284 - Improper Access Control](https://cwe.mitre.org/data/definitions/284)

  - STIG Viewer - [Application Security and
  Development: V-222620](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222620) - Application web servers must be on a separate network segment from the application and database servers.
