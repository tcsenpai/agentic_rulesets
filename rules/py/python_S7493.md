# Async functions should not contain synchronous file operations

**Key:** `python:S7493`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

**Tags:** `anyio`, `async`, `asyncio`, `trio`

## Root Cause

Using synchronous file operations like `open()` in asynchronous code blocks the entire event loop. This undermines the primary advantage
of asynchronous programming - the ability to perform concurrent operations without blocking execution.

When an async function makes a synchronous file operation:

  - The event loop is completely blocked until the file I/O operation completes

  - No other coroutines can run during this time, even if they’re ready to execute

  - The responsiveness of the application is degraded

  - In server applications, this can cause timeouts or failures for other concurrent requests

Instead, async libraries provide mechanisms to handle file operations asynchronously:

  - `aiofiles` library for asyncio

  - `trio.open_file()` for Trio

  - `anyio.open_file()` for AnyIO

Using these constructs allows other tasks to continue executing while waiting for the potentially blocking file operation to complete.

## Introduction

This rule raises an issue when synchronous file operations like `open()` are used within asynchronous functions.

## How To Fix (Trio)

Use `trio.open_file()` to handle file operations asynchronously.

#### Noncompliant code example

```

async def read_config():
    with open("config.json", "r") as file:  # Noncompliant
        data = file.read()
    return data

```

#### Compliant solution

```

import trio

async def read_config():
    async with await trio.open_file("config.json", "r") as file: # Compliant
        data = await file.read()
    return data

```

## How To Fix (AnyIO)

Use `anyio.open_file()` to handle file operations asynchronously.

#### Noncompliant code example

```

async def read_config():
    with open("config.json", "r") as file:  # Noncompliant
        data = file.read()
    return data

```

#### Compliant solution

```

import anyio

async def read_config():
    async with await anyio.open_file("config.json", "r") as file: # Compliant
        data = await file.read()
    return data

```

## Resources

### Documentation

  - Trio - [trio.open_file() documentation](https://trio.readthedocs.io/en/stable/reference-io.html#trio.open_file)

  - AnyIO - [File I/O in AnyIO](https://anyio.readthedocs.io/en/stable/fileio.html)

  - Aiofiles - [aiofiles project](https://github.com/Tinche/aiofiles)

### Articles & blog posts

  - Python - [Async IO in Python](https://realpython.com/async-io-python/)

## How To Fix (Asyncio)

The standard library’s `asyncio` package doesn’t provide built-in asynchronous file I/O operations. Use the `aiofiles`
library to handle file operations asynchronously.

#### Noncompliant code example

```

async def read_config():
    with open("config.json", "r") as file:  # Noncompliant
        data = file.read()
    return data

```

#### Compliant solution

```

import aiofiles

async def read_config():
    async with aiofiles.open("config.json", "r") as file: # Compliant
        data = await file.read()
    return data

```
