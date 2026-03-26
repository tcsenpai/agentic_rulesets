# Cancellation scopes should contain checkpoints

**Key:** `python:S7490`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: HIGH

**Tags:** `anyio`, `async`, `asyncio`, `trio`

## How To Fix (Trio)

#### Noncompliant code example

```

import trio

async def process_data(data):
    async with trio.move_on_after(1.0):  # Noncompliant
        result = expensive_computation(data)
        return result

```

#### Compliant solution

```

import trio

async def process_data(data):
    async with trio.move_on_after(1.0):  # Compliant
        result = expensive_computation(data)
        await trio.lowlevel.checkpoint()
        return result

```

## Resources

### Documentation

  - Trio documentation - [Cancellation and
  timeouts](https://trio.readthedocs.io/en/stable/reference-core.html#cancellation-and-timeouts)

  - AnyIO documentation - [Timeouts](https://anyio.readthedocs.io/en/stable/cancellation.html#timeouts)

## Introduction

This rule raises an issue when a cancellation scope (timeout context) is used without any checkpoints making the timeout functionality
ineffective.

## How To Fix (AnyIO)

#### Noncompliant code example

```

import anyio

async def process_data(data):
    async with anyio.move_on_after(1.0):  # Noncompliant
        result = expensive_computation(data)
        return result

```

#### Compliant solution

```

import anyio

async def process_data(data):
    async with anyio.move_on_after(1.0):  # Compliant
        result = expensive_computation(data)
        await anyio.lowlevel.checkpoint()
        return result

```

## Root Cause

When using asynchronous programming with libraries like `trio` or `anyio`, cancellation scopes (timeout contexts) are used to
implement timeouts and cancellation. However, these mechanisms only work when there are checkpoints within the scope where cancellation can occur.
Without any checkpoints, the timeout will never be triggered, making it ineffective.

A checkpoint is a point in the code where cancellation can be detected and acted upon. Common checkpoints include:

  - Explicit calls to the checkpoint method of the used framework

  - `yield` statements

  - `await` statements

### What is the potential impact?

Without proper checkpoints in cancel scopes:

  - Timeouts won’t work as expected

  - Resources might be held longer than intended

  - The application might become unresponsive or hang

  - Cancellation operations won’t be honored

## How To Fix (Asyncio)

There is no direct checkpoint method in `asyncio`, but you can use `await asyncio.sleep(0)` as a workaround.

#### Noncompliant code example

```

import asyncio

async def process_data(data):
    try:
        async with asyncio.timeout(1.0):  # Noncompliant
            result = expensive_computation(data)
            return result
    except asyncio.TimeoutError:
        return None

```

#### Compliant solution

```

import asyncio

async def process_data(data):
    try:
        async with asyncio.timeout(1.0):  # Compliant
            result = expensive_computation(data)
            await asyncio.sleep(0)
            return result
    except asyncio.TimeoutError:
        return None

```
