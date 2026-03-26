# Async functions should not contain input() calls

**Key:** `python:S7501`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

**Tags:** `anyio`, `async`, `asyncio`, `trio`

## How To Fix (Asyncio)

You can use `asyncio.to_thread()` to run the `input()` function in a separate thread.

#### Noncompliant code example

```

import asyncio

async def get_name():
    print("Please enter your name:")
    name = input() # Noncompliant
    return name

```

#### Compliant solution

```

import asyncio

async def get_name():
    print("Please enter your name:")
    name = await asyncio.to_thread(input) # Compliant
    return name

```

## How To Fix (AnyIO)

You can use `anyio.to_thread.run_sync()` to run the `input()` function in a separate thread.

#### Noncompliant code example

```

import anyio

async def get_name():
    print("Please enter your name:")
    name = input() # Noncompliant
    return name

```

#### Compliant solution

```

import anyio

async def get_name():
    print("Please enter your name:")
    name = await anyio.to_thread.run_sync(input) # Compliant
    return name

```

## Resources

### Documentation

  - Python asyncio - [Running in threads](https://docs.python.org/3/library/asyncio-task.html#asyncio.to_thread)

  - Trio - [Putting blocking I/O into worker
  threads](https://trio.readthedocs.io/en/stable/reference-core.html#trio.to_thread.run_sync)

  - AnyIO - [Calling synchronous code
  from a worker thread](https://anyio.readthedocs.io/en/stable/threads.html#calling-synchronous-code-from-a-worker-thread)

### Articles & blog posts

  - Python - [Concurrency and Parallelism in Python](https://realpython.com/python-concurrency/)

## How To Fix (Trio)

You can use `trio.to_thread.run_sync()` to run the `input()` function in a separate thread.

#### Noncompliant code example

```

import trio

async def get_name():
    print("Please enter your name:")
    name = input() # Noncompliant
    return name

```

#### Compliant solution

```

import trio

async def get_name():
    print("Please enter your name:")
    name = await trio.to_thread.run_sync(input) # Compliant
    return name

```

## Introduction

This rule raises an issue when the built-in `input()` function is called in an asynchronous function.

## Root Cause

In Python’s asynchronous programming (using `asyncio`, `Trio`, or `AnyIO`), an event loop manages concurrent tasks
by having them yield control during time-consuming operations, enabling other tasks to run.

However, the synchronous `input()` function blocks the current thread until user input is received, and when called from a coroutine, it
blocks the entire event loop, preventing other tasks from executing and making the application unresponsive - effectively defeating the purpose of
asynchronous programming for applications requiring concurrent operations or user interaction.
