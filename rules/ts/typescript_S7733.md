# HTTP GET and HEAD requests should not include a request body

**Key:** `typescript:S7733`
**Type:** BUG
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW
- **RELIABILITY**: MEDIUM

**Tags:** `fetch`, `http`, `runtime-error`

## Root Cause

The HTTP specification defines that GET and HEAD requests should not contain a request body. When you provide a body with these methods, the Fetch
API throws a `TypeError` at runtime.

GET requests are designed to retrieve data from a server without modifying anything. Including a body contradicts this purpose and violates HTTP
standards. Similarly, HEAD requests are meant to retrieve only headers, making a body meaningless.

When no method is specified in fetch options, GET is used by default. This means that providing a body without explicitly setting a method like
POST will also cause the same error.

This issue typically occurs when developers copy request code between different HTTP methods without adjusting the options appropriately.

### What is the potential impact?

This code will throw a `TypeError` at runtime, causing the application to crash or behave unexpectedly. Users may experience broken
functionality, and the error might not be caught during development if the problematic code path isn’t tested thoroughly.

### How to fix?

Remove the body option when using GET requests (default method).

#### Non-compliant code example

```

const response = await fetch('/', {body: 'foo=bar'}); // Noncompliant

```

#### Compliant code example

```

const response = await fetch('/');

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [no-invalid-fetch-options](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/no-invalid-fetch-options.md)

- 
MDN - fetch() - [Complete documentation for the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/fetch)

- 
MDN - Request constructor - [Documentation for the Request constructor](https://developer.mozilla.org/en-US/docs/Web/API/Request/Request)

- 
HTTP request methods - [Overview of HTTP request methods and their purposes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods)

### Standards

- 
RFC 7231 - HTTP/1.1 Semantics - [HTTP specification defining GET request semantics](https://tools.ietf.org/html/rfc7231#section-4.3.1)

## Introduction

This rule raises an issue when `fetch()` or `new Request()` is called with a body option while using GET or HEAD methods.
