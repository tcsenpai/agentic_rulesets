# TaskGroup/Nursery should not be used for a single start call

**Key:** `python:S7513`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `anyio`, `async`, `asyncio`, `trio`

## How To Fix (Trio)

Replace the nursery with a direct function call when the nursery body contains only a single `start_soon()` or `start()`
call.

#### Noncompliant code example

```

import trio

async def worker_task():
    await trio.sleep(1)

async def main():
    # Unnecessary nursery for a single task
    async with trio.open_nursery() as nursery:
        nursery.start_soon(worker_task)

```

#### Compliant solution

```

import trio

async def worker_task():
    await trio.sleep(1)

async def main():
    # Direct function call is simpler and more efficient
    await worker_task()

```

## How To Fix (Asyncio)

Replace the TaskGroup with a direct function call when the TaskGroup body contains only a single `create_task()` call.

#### Noncompliant code example

```

import asyncio

async def worker_task():
    await asyncio.sleep(1)

async def main():
    # Unnecessary TaskGroup for a single task
    async with asyncio.TaskGroup() as tg:
        tg.create_task(worker_task())

```

#### Compliant solution

```

import asyncio

async def worker_task():
    await asyncio.sleep(1)

async def main():
    # Direct function call is simpler and more efficient
    await worker_task()

```

## Resources

### Documentation

  - Asyncio documentation - [Task Groups](https://docs.python.org/3/library/asyncio-task.html#task-groups)

  - Trio documentation - [Nurseries and spawning](https://trio.readthedocs.io/en/latest/reference-core.html#nurseries-and-spawning)

  - AnyIO documentation - [Creating and managing
  tasks](https://anyio.readthedocs.io/en/stable/tasks.html#creating-and-managing-tasks)

## Root Cause

TaskGroup and Nursery are powerful tools for structured concurrency that automatically manage the lifecycle of multiple concurrent tasks. However,
when they are used to spawn only a single task that doesn’t need the nursery/TaskGroup instance itself, they add unnecessary overhead and
complexity.

The main issues with using TaskGroup and Nursery for single tasks are:

  - **Unnecessary overhead**: Creating a nursery or TaskGroup involves additional setup and teardown that serves no purpose when only
  one task is spawned

  - **Misleading code**: The presence of a nursery suggests that multiple tasks will be managed, which can be confusing

  - **Reduced readability**: The structured concurrency syntax is more verbose than a simple function call

### What is the potential impact?

  - **Performance**: Minor performance overhead from unnecessary nursery/TaskGroup creation

  - **Maintainability**: Code is more complex than necessary, making it harder to understand and maintain

  - **Code clarity**: The intent of the code is obscured by unnecessary structured concurrency constructs

## Introduction

This rule raises when a TaskGroup or Nursery body contains only a single call to `.start` or `.start_soon` without passing
itself as a parameter.

## How To Fix (AnyIO)

Replace the task group with a direct function call when the task group body contains only a single `start_soon()` or
`start()` call.

#### Noncompliant code example

```

import anyio

async def worker_task():
    await anyio.sleep(1)

async def main():
    # Unnecessary task group for a single task
    async with anyio.create_task_group() as tg:
        tg.start_soon(worker_task)

```

#### Compliant solution

```

import anyio

async def worker_task():
    await anyio.sleep(1)

async def main():
    # Direct function call is simpler and more efficient
    await worker_task()

```
