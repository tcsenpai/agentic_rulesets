# Endpoints returning 204 status should have an empty response body

**Key:** `python:S8400`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: BLOCKER

**Tags:** `api`, `fastapi`, `http`

## Resources

### Documentation

  - FastAPI Response Status Code - [Official FastAPI documentation on
  changing response status codes](https://fastapi.tiangolo.com/advanced/response-change-status-code/)

  - FastAPI Custom Response - [Official FastAPI documentation on custom
  responses](https://fastapi.tiangolo.com/advanced/custom-response/)

  - RFC 7231 - HTTP/1.1 Semantics: 204 No Content - [HTTP specification defining the 204
  No Content status code](https://tools.ietf.org/html/rfc7231#section-6.3.5)

## Root Cause

The HTTP 204 (No Content) status code indicates that the server successfully processed the request but is not returning any content. According to
[RFC 7231](https://tools.ietf.org/html/rfc7231#section-6.3.5), a 204 response must not contain a message body.

In FastAPI, if you define an endpoint with `status_code=204` but don’t explicitly handle the response, the framework may send a small
response body (typically 4 bytes containing `null`). This violates the HTTP specification and can cause issues with:

  - HTTP clients that strictly validate response formats

  - Proxies and caching layers that expect empty bodies for 204 responses

  - API consumers relying on standard HTTP behavior

The problem occurs because FastAPI’s default serialization behavior attempts to serialize the return value, even when the status code indicates no
content should be sent.

### What is the potential impact?

This issue can lead to:

  - **Protocol violations**: The response doesn’t comply with HTTP specifications, which may cause unexpected behavior in strict HTTP
  clients

  - **Interoperability problems**: Some clients, proxies, or middleware may reject or mishandle responses that have a body with a 204
  status code

  - **Confusion for API consumers**: Developers using your API may be confused by receiving content when the status code explicitly
  indicates there should be none

## Introduction

This is an issue when a FastAPI endpoint is configured with `status_code=204` but does not explicitly return `None` or use
the `Response` class to ensure an empty body.

## How To Fix (FastAPI)

Return `None` explicitly from the endpoint function. This ensures FastAPI sends an empty response body.

#### Noncompliant code example

```

from fastapi import FastAPI

app = FastAPI()

@app.delete("/resource/{id}", status_code=204)
def delete_resource(id: int):
    # Delete the resource
    ...  # Noncompliant

```

#### Compliant solution

```

from fastapi import FastAPI

app = FastAPI()

@app.delete("/resource/{id}", status_code=204)
def delete_resource(id: int):
    # Delete the resource
    return None

```

Use the `Response` class with `status_code=204`. This gives you explicit control over the response and guarantees no content
is sent.

#### Noncompliant code example

```

from fastapi import FastAPI

app = FastAPI()

@app.put("/resource/{id}/archive", status_code=204)
def archive_resource(id: int):
    # Archive the resource
    ...  # Noncompliant

```

#### Compliant solution

```

from fastapi import FastAPI, Response

app = FastAPI()

@app.put("/resource/{id}/archive", status_code=204)
def archive_resource(id: int):
    # Archive the resource
    return Response(status_code=204)

```
