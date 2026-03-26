# CORSMiddleware should be added last in the middleware chain

**Key:** `python:S8414`
**Type:** CODE_SMELL
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: BLOCKER
- **RELIABILITY**: BLOCKER

**Tags:** `configuration`, `cors`, `fastapi`, `middleware`

## Introduction

This is an issue when `CORSMiddleware` is added to a FastAPI application and then followed by additional middleware using
`add_middleware()`.

## Resources

### Documentation

  - FastAPI CORS Documentation - [Official FastAPI documentation on CORS middleware
  configuration](https://fastapi.tiangolo.com/tutorial/cors/)

  - FastAPI Middleware Documentation - [Official FastAPI documentation explaining
  middleware execution order](https://fastapi.tiangolo.com/tutorial/middleware/)

  - Starlette Middleware Documentation - [Starlette middleware documentation (FastAPI is built on
  Starlette)](https://www.starlette.io/middleware/)

## Root Cause

In FastAPI, middleware is executed in reverse order of how it’s added to the application. When you call `app.add_middleware()`, each
middleware wraps the previous one, forming a stack.

Think of it like wrapping a gift: the first layer you add becomes the innermost layer, and the last layer you add becomes the outermost layer. When
processing a request, FastAPI starts from the outermost layer and works its way in.

CORS (Cross-Origin Resource Sharing) middleware needs to add specific HTTP headers to responses to allow browsers to make cross-origin requests.
For these headers to be present on all responses - including those modified by other middleware - CORSMiddleware must be the outermost layer.

If you add other middleware after CORSMiddleware, those middleware will wrap around it and process requests/responses outside of the CORS layer.
This means:

  - CORS headers may not be added to responses modified by the outer middleware

  - Preflight requests may not be handled correctly

  - Cross-origin requests from browsers will fail

### What is the potential impact?

When CORSMiddleware is not positioned correctly, cross-origin requests from web browsers will fail. This breaks the functionality of web
applications that need to make API calls from a different domain.

Users will see errors in their browser console, and features that depend on cross-origin requests will not work. This can affect:

  - Single-page applications (SPAs) hosted on different domains

  - Mobile apps using web views

  - Third-party integrations

  - Development environments where frontend and backend run on different ports

## How To Fix

Move the `CORSMiddleware` configuration to be the last `add_middleware()` call in your application setup. Add all other
middleware before adding CORSMiddleware.

#### Noncompliant code example

```

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(GZipMiddleware)  # Noncompliant

```

#### Compliant solution

```

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware

app = FastAPI()

app.add_middleware(GZipMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

```
