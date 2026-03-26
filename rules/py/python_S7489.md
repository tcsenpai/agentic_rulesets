# Async functions should not contain synchronous OS calls

**Key:** `python:S7489`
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

## How To Fix (AnyIO)

Use `anyio.to_thread.run_sync()` to run blocking OS calls in a worker thread.

#### Noncompliant code example

```

import os

async def wait_for_child_process(pid):
    pid, status = os.waitpid(pid, 0)  # Noncompliant
    return status

```

#### Compliant solution

```

import anyio
import os

async def wait_for_child_process(pid):
    pid, status = await anyio.to_thread.run_sync(
        os.waitpid, pid, 0
    )
    return status

```

## Resources

### Documentation

  - Python asyncio - [run_in_executor()
  documentation](https://docs.python.org/3/library/asyncio-eventloop.html#asyncio.loop.run_in_executor)

  - Trio - [to_thread.run_sync() documentation](https://trio.readthedocs.io/en/stable/reference-core.html#trio.to_thread.run_sync)

  - AnyIO - [Thread handling](https://anyio.readthedocs.io/en/stable/threads.html)

  - Python OS - [os.waitpid() documentation](https://docs.python.org/3/library/os.html#os.waitpid)

### Articles & blog posts

  - Python - [Concurrency and Parallelism in Python](https://realpython.com/python-concurrency/)

## Root Cause

Using synchronous operating system calls like `os.wait()`, `os.waitpid()`, or similar functions in asynchronous code blocks
the entire event loop. This undermines the primary advantage of asynchronous programming - the ability to perform concurrent operations without
blocking execution.

When an async function makes a synchronous OS call:

  - The event loop is completely blocked until the OS operation completes

  - No other coroutines can run during this time, even if they’re ready to execute

  - The responsiveness of the application is degraded

  - In server applications, this can cause timeouts or failures for other concurrent requests

Instead, async libraries provide mechanisms to run blocking operations in separate threads without blocking the event loop:

  - `asyncio.loop.run_in_executor()` for asyncio

  - `trio.to_thread.run_sync()` for Trio

  - `anyio.to_thread.run_sync()` for AnyIO

Using these constructs allows other tasks to continue executing while waiting for the blocking OS call to complete.

## How To Fix (Trio)

Use `trio.to_thread.run_sync()` to run blocking OS calls in a worker thread.

#### Noncompliant code example

```

import os

async def wait_for_child_process(pid):
    pid, status = os.waitpid(pid, 0)  # Noncompliant
    return status

```

#### Compliant solution

```

import trio
import os

async def wait_for_child_process(pid):
    pid, status = await trio.to_thread.run_sync(
        os.waitpid, pid, 0
    )
    return status

```

## Introduction

This rule raises an issue when synchronous OS calls like `os.wait()` are used within asynchronous functions.

## How To Fix (Asyncio)

Use `asyncio.loop.run_in_executor()` to run blocking OS calls in a separate thread pool.

#### Noncompliant code example

```

import os

async def wait_for_child_process(pid):
    pid, status = os.waitpid(pid, 0)  # Noncompliant
    return status

```

#### Compliant solution

```

import asyncio
import os

async def wait_for_child_process(pid):
    loop = asyncio.get_running_loop()
    pid, status = await loop.run_in_executor(
        None,
        os.waitpid, pid, 0
    )
    return status

```
