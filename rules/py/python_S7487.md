# Async functions should not contain synchronous subprocess calls

**Key:** `python:S7487`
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

Using synchronous subprocess calls like `subprocess.Popen` or similar functions in asynchronous code blocks the entire event loop. This
undermines the primary advantage of asynchronous programming - the ability to perform concurrent operations without blocking execution.

When an async function makes a synchronous call to create a subprocess:

  - The event loop is completely blocked until the subprocess operation completes

  - No other coroutines can run during this time, even if they’re ready to execute

  - The responsiveness of the application is degraded

  - In server applications, this can cause timeouts or failures for other concurrent requests

Instead, async libraries provide dedicated APIs for running subprocesses in a non-blocking way:

  - `asyncio.create_subprocess_exec()` and `asyncio.create_subprocess_shell()` for asyncio

  - `trio.run_process()` for Trio

  - `anyio.run_process()` for AnyIO

Using these APIs allows other tasks to continue executing while waiting for the subprocess to complete.

## How To Fix (Trio)

Replace synchronous subprocess calls with `trio.run_process()`, which handles both command arrays and shell commands.

#### Noncompliant code example

```

import trio
import subprocess

async def download_files():
    result = subprocess.run(["wget", "https://example.com/file.zip"])  # Noncompliant

```

#### Compliant solution

```

import trio

async def download_files():
    result = await trio.run_process(["wget", "https://example.com/file.zip"])

```

## Introduction

This rule raises an issue when synchronous subprocess calls are used within asynchronous functions.

## How To Fix (Asyncio)

Replace synchronous subprocess calls with `asyncio.create_subprocess_exec()` or `asyncio.create_subprocess_shell()` depending
on whether you need to run a specific command with arguments or a shell command string.

#### Noncompliant code example

```

import subprocess

async def process_data():
    subprocess.run(["wget", "https://example.com/file.zip"])  # Noncompliant

```

#### Compliant solution

```

import asyncio

async def process_data():
    proc = await asyncio.create_subprocess_exec("wget", "https://example.com/file.zip")
    result = await proc.wait()

```

## Resources

### Documentation

  - Python asyncio - [Subprocess](https://docs.python.org/3/library/asyncio-subprocess.html)

  - Trio - [run_process() documentation](https://trio.readthedocs.io/en/stable/reference-io.html#trio.run_process)

  - AnyIO - [Subprocesses](https://anyio.readthedocs.io/en/stable/subprocesses.html)

### Articles & blog posts

  - Python - [Concurrency and Parallelism in Python](https://realpython.com/python-concurrency/)

## How To Fix (AnyIO)

Replace synchronous subprocess calls with `anyio.run_process()`, which works similar to Trio’s API and supports both command arrays and
shell commands.

#### Noncompliant code example

```

import subprocess

async def process_image():
    result = subprocess.run(["wget", "https://example.com/file.zip"])  # Noncompliant

```

#### Compliant solution

```

import anyio

async def process_image():
    result = await anyio.run_process(["wget", "https://example.com/file.zip"])

```
