# Async functions should not contain synchronous HTTP client calls

**Key:** `python:S7499`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

**Tags:** `anyio`, `async`, `asyncio`, `http`, `trio`

## Introduction

This rule raises an issue when synchronous HTTP client calls are used within asynchronous functions.

## How To Fix

Replace synchronous HTTP clients with asynchronous alternatives. The `httpx.AsyncClient` is recommended as it provides a consistent API
across asyncio, Trio, and AnyIO frameworks.

#### Noncompliant code example

```

import requests

async def fetch_data():
    response = requests.get("https://api.example.com/data")  # Noncompliant
    return response.json()

```

#### Compliant solution

Using httpx.AsyncClient (works with asyncio, Trio, and AnyIO):

```

import httpx

async def fetch_data():
    async with httpx.AsyncClient() as client:
        response = await client.get("https://api.example.com/data")
        return response.json()

```

## Resources

### Documentation

  - HTTPX - [Async Usage](https://www.python-httpx.org/async/)

  - AIOHTTP - [Client Quickstart](https://docs.aiohttp.org/en/stable/client_quickstart.html)

  - Asks - [Documentation](https://asks.readthedocs.io/en/latest/)

### Articles & blog posts

  - Python - [Async IO in Python](https://realpython.com/async-io-python/)

## Root Cause

Using synchronous HTTP clients like `urllib3`, `requests`, or `httpx.Client` in asynchronous code blocks the
entire event loop. This undermines the primary advantage of asynchronous programming - the ability to perform concurrent operations without blocking
execution.

When an async function makes a synchronous HTTP request:

  - The event loop is completely blocked until the HTTP operation completes

  - No other coroutines can run during this time, even if they’re ready to execute

  - The responsiveness of the application is degraded

  - In server applications, this can cause timeouts or failures for other concurrent requests

Instead, async-compatible HTTP clients should be used:

  - `httpx.AsyncClient` - works with asyncio, Trio, and AnyIO

  - `aiohttp.ClientSession` - works with asyncio

  - `asks` - works with Trio and asyncio

Using these libraries allows other tasks to continue executing while waiting for HTTP responses, significantly improving application performance
and responsiveness.
