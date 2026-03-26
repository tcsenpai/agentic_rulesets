# Asynchronous functions should not accept timeout parameters

**Key:** `python:S7483`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** FOCUSED (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `anyio`, `async`, `asyncio`, `trio`

## Resources

### Documentation

  - Asyncio documentation - [Timeouts](https://docs.python.org/3/library/asyncio-task.html#asyncio.timeout)

  - Trio documentation - [Cancellation and
  timeouts](https://trio.readthedocs.io/en/stable/reference-core.html#cancellation-and-timeouts)

  - AnyIO documentation - [Timeouts](https://anyio.readthedocs.io/en/stable/cancellation.html#timeouts)

## Root Cause

Modern asynchronous Python libraries like `asyncio`, `anyio`, and `trio` promote a principle called
**structured concurrency**. A key aspect of this is that the caller of an asynchronous function should be responsible for managing
timeouts and cancellation, not the callee.

When an `async` function accepts a `timeout` parameter, it violates this principle:

  1. **Coupling between logic and timeout handling**: The function dictates how the timeout is handled internally, rather than letting
  the caller decide.

  2. **Preempting caller control**: The caller might want to enforce a different timeout duration or coordinate timeouts across several
  concurrent operations. An internal timeout parameter makes this difficult or impossible.

  3. **Reducing composability**: Combining functions that manage their own timeouts can lead to complex and unpredictable behavior,
  especially when nesting calls or running tasks concurrently under a shared deadline.

Instead, the caller should use the timeout features provided by the concurrency library (e.g., `async with asyncio.timeout()` or
`with trio.move_on_after()`). This separates the concern of what the function does from how long the caller is willing to wait for it.

## How To Fix (AnyIO)

#### Noncompliant code example

```

import anyio

async def example_function(timeout): # Noncompliant
    await anyio.sleep(timeout)

async def main():
    await example_function(5)

anyio.run(main)

```

#### Compliant solution

```

import anyio

async def example_function():
    await anyio.sleep(5)

async def main():
    with anyio.move_on_after(5): # Compliant
        await example_function()

anyio.run(main)

```

## How To Fix (Trio)

#### Noncompliant code example

```

import trio

async def example_function(timeout): # Noncompliant
    await trio.sleep(timeout)

async def main():
    await example_function(5)

trio.run(main)

```

#### Compliant solution

```

import trio

async def example_function():
    await trio.sleep(5)

async def main():
    with trio.move_on_after(5): # Compliant
        await example_function()

trio.run(main)

```

## How To Fix (Asyncio)

#### Noncompliant code example

```

import asyncio

async def example_function(timeout): # Noncompliant
    await asyncio.sleep(timeout)

async def main():
    await example_function(5)

```

#### Compliant solution

```

import asyncio

async def example_function():
    await asyncio.sleep(5)

async def main():
    async with asyncio.timeout(5): # Compliant
        await example_function()

```

## Introduction

This rule raises an issue when an asynchronous function accepts a `timeout` parameter instead of using the timeout context managers.
