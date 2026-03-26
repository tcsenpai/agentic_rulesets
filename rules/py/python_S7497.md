# Cancellation exceptions should be re-raised after cleanup

**Key:** `python:S7497`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH
- **MAINTAINABILITY**: MEDIUM

**Tags:** `anyio`, `async`, `asyncio`, `trio`

## Resources

### Documentation

  - Asyncio documentation - [Task Cancellation](https://docs.python.org/3/library/asyncio-task.html#task-cancellation)

  - Trio documentation - [Exceptions and warnings](https://trio.readthedocs.io/en/latest/reference-core.html#trio.Cancelled)

  - AnyIO documentation - [Timeouts](https://anyio.readthedocs.io/en/stable/cancellation.html#timeouts)

## How To Fix (Asyncio)

If you need to catch cancellation exceptions for cleanup purposes, make sure to re-raise them after your cleanup code.

Alternatively, you could add a specific handler for cancellation exceptions before your general exception handler.

#### Noncompliant code example

```

import asyncio

async def compute_result(data): ...

async def process_data(data):
    try:
        result = await compute_result(data)
        return result
    except asyncio.CancelledError:
        return  # Noncompliant

```

#### Compliant solution

```

import asyncio

async def compute_result(data): ...

async def process_data(data):
    try:
        result = await compute_result(data)
        return result
    except asyncio.CancelledError:  # Compliant
        raise

```

## Root Cause

Asynchronous frameworks like `asyncio`, `trio`, and `anyio` use special exceptions to signal that a task or
operation should be cancelled. These exceptions are not typical errors indicating a logical flaw in the task but are directives for the task to
terminate its execution prematurely and perform necessary cleanup.

When a task is cancelled, the framework typically injects this cancellation exception into it. The task is expected to:

  - Catch this specific cancellation exception.

  - Perform any urgent and brief cleanup actions (e.g., releasing locks or other resources).

  - Re-raise the cancellation exception.

If a cancellation exception is caught and not re-raised (e.g., it’s suppressed with a `pass` statement, only logged, the handler returns
normally, or a different exception is raised instead), the cancellation signal is effectively "swallowed".

This prevents the framework and any calling code from knowing that the task has acknowledged the cancellation and is stopping. The task might even
continue running parts of its code after the `except` block, which is contrary to the purpose of cancellation.

Properly propagating cancellation exceptions is crucial for the cooperative multitasking model these frameworks rely on.

### What is the potential impact?

Suppressing cancellation exceptions can lead to significant problems:

  - **Unresponsive Applications**: Tasks ignoring cancellation may run indefinitely, making the application unresponsive to shutdown
  signals.

  - **Resource Leaks**: Tasks not stopping properly can leave resources (files, connections, locks) unreleased, leading to resource
  exhaustion.

  - **Incorrect State**: Partial execution of cancelled operations can leave the application in an inconsistent state, risking data
  corruption.

  - **Debugging Difficulties**: Troubleshooting why tasks continue running or why shutdown fails becomes challenging.

  - **Broken Abstractions**: Reliable cancellation is essential for async patterns and libraries; ignoring it breaks timeouts and task
  groups.

## Introduction

This rule raises an issue when a cancellation excception is caught without re-raising it.

## How To Fix (AnyIO)

If you need to catch cancellation exceptions for cleanup purposes, make sure to re-raise them after your cleanup code.

Alternatively, you could add a specific handler for cancellation exceptions before your general exception handler.

#### Noncompliant code example

```

import anyio

async def compute_result(data): ...

async def process_data(data):
    try:
        result = await compute_result(data)
        return result
    except anyio.get_cancelled_exc_class():  # Noncompliant
        return

```

#### Compliant solution

```

import anyio

async def compute_result(data): ...

async def process_data(data):
    try:
        result = await compute_result(data)
        return result
    except anyio.get_cancelled_exc_class():  # Compliant
        raise

```

### Pitfalls

Asynchronous cleanup operations in `except CancelledError` or `finally` blocks can themselves be interrupted by cancellation.
While `asyncio.shield()` (or library equivalents) can protect critical cleanup code, use it sparingly as it may delay shutdown.

## How To Fix (Trio)

If you need to catch cancellation exceptions for cleanup purposes, make sure to re-raise them after your cleanup code.

Alternatively, you could add a specific handler for cancellation exceptions before your general exception handler.

#### Noncompliant code example

```

import trio

async def compute_result(data): ...

async def process_data(data):
    try:
        result = await compute_result(data)
        return result
    except trio.Cancelled:  # Noncompliant
        return

```

#### Compliant solution

```

import trio

async def compute_result(data): ...

async def process_data(data):
    try:
        result = await compute_result(data)
        return result
    except trio.Cancelled:  # Compliant
        raise

```
