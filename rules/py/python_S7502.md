# Asyncio tasks should be saved to prevent premature garbage collection

**Key:** `python:S7502`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

**Tags:** `async`, `asyncio`, `pitfall`

## How To Fix

To properly handle asyncio tasks:

  - Store the task in a variable or collection

  - Eventually await the task, either directly or using `asyncio.gather()`, `asyncio.wait()`, or similar functions

  - Consider using `asyncio.TaskGroup` (available in Python 3.11+) for structured concurrency with better cancellation semantics and
  error handling

#### Noncompliant code example

```

import asyncio

async def fetch_data():
    asyncio.create_task(process_data()) # Noncompliant: task may be garbage collected before completion

async def process_data():
    await asyncio.sleep(1)
    return {"result": "processed"}

```

#### Compliant solution

```

import asyncio

async def fetch_data():
    task = asyncio.create_task(process_data()) # Compliant
    await task

async def process_data():
    await asyncio.sleep(1)
    return {"result": "processed"}

```

Or, using TaskGroup (Python 3.11+):

```

import asyncio

async def fetch_data():
    async with asyncio.TaskGroup() as tg:
        # Tasks are managed by the TaskGroup and won't be garbage collected
        tg.create_task(process_data())

async def process_data():
    await asyncio.sleep(1)
    return {"result": "processed"}

```

## Introduction

This rule raises an issue when `asyncio.create_task()` or `asyncio.ensure_future()` is called without saving the returned
task.

## Resources

### Documentation

  - Python asyncio - [create_task() documentation](https://docs.python.org/3/library/asyncio-task.html#asyncio.create_task)

  - Python asyncio - [ensure_future() documentation](https://docs.python.org/3/library/asyncio-future.html#asyncio.ensure_future)

  - Python asyncio - [Developing with asyncio](https://docs.python.org/3/library/asyncio-dev.html#asyncio-dev)

  - Python asyncio - [Task Object](https://docs.python.org/3/library/asyncio-task.html#task-object)

  - Python asyncio - [TaskGroup documentation](https://docs.python.org/3/library/asyncio-task.html#asyncio.TaskGroup)

## Root Cause

When creating asyncio tasks with `asyncio.create_task()` or `asyncio.ensure_future()`, you create independent units of work
that execute concurrently. However, if you don’t save the returned task object in a variable or collection, the task may be garbage collected at any
time, even before it’s done.

This happens because the event loop only maintains a weak reference to tasks. Without a strong reference:

  - Tasks may be terminated unpredictably before completion

  - Application behavior becomes inconsistent and difficult to debug

  - Exceptions raised within the task are silently ignored

  - Results of the task execution are lost

  - Resources may not be properly released

For a task to run to completion and handle exceptions properly, you must save the task reference and eventually await it.
