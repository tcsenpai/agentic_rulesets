# Django middleware should call super().__init__() with appropriate parameters

**Key:** `pythonenterprise:S8486`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonenterprise

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **RELIABILITY**: BLOCKER

**Tags:** `django`, `initialization`, `middleware`

## How To Fix

Call `super().__init__()` in your custom middleware’s `__init__()` method, passing the required parameters. At minimum,
Django middleware requires the `get_response` parameter. Some middleware classes also accept additional parameters like
`settings`.

#### Noncompliant code example

```

from django.utils.deprecation import MiddlewareMixin

class CustomMiddleware(MiddlewareMixin):
    def __init__(self, get_response=None):
        # Noncompliant: missing super().__init__() call
        self.get_response = get_response
        self.custom_setting = True

```

#### Compliant solution

```

from django.utils.deprecation import MiddlewareMixin

class CustomMiddleware(MiddlewareMixin):
    def __init__(self, get_response=None):
        super().__init__(get_response)
        self.custom_setting = True

```

## Root Cause

Django middleware classes follow a specific initialization pattern that requires proper parameter passing through the inheritance chain. When you
subclass a middleware class, the parent class expects to receive certain parameters (typically `get_response` and optionally
`settings`) to set up its internal state correctly.

If you don’t call `super().__init__()` with these parameters, several problems can occur:

  - The parent middleware’s initialization logic is completely skipped, leaving it in an incomplete state

  - Required attributes may not be set, leading to `AttributeError` exceptions when the middleware tries to process requests

  - The middleware chain may break, causing requests to fail or behave unexpectedly

  - The application may appear to work in some cases but fail unpredictably in others

Django’s middleware system relies on a contract where each middleware in the chain properly initializes itself and passes control to the next
middleware. Breaking this contract by not calling the parent’s `__init__()` method violates the expected behavior and can cause subtle bugs
that are difficult to diagnose.

### What is the potential impact?

The application may experience runtime failures when processing requests through the middleware chain. In the best case, you’ll get an immediate
`AttributeError` that makes the problem obvious. In the worst case, the middleware may appear to work but have incomplete initialization
that causes intermittent failures or security issues.

This can lead to:

  - Request processing failures that result in 500 errors for users

  - Incomplete middleware functionality where some features work but others don’t

  - Difficult-to-debug issues that only appear under specific conditions

  - Potential security vulnerabilities if security-related middleware is not properly initialized

## Introduction

This rule raises an issue when creating custom Django middleware by subclassing existing middleware classes and the `__init__()` method
does not call `super().__init__()` with the required parameters.

## Resources

### Documentation

  - Django Documentation - [Middleware](https://docs.djangoproject.com/en/stable/topics/http/middleware/)

  - Django Reference - [Middleware](https://docs.djangoproject.com/en/stable/ref/middleware/)

  - Python Documentation - [super()](https://docs.python.org/3/library/functions.html#super)
