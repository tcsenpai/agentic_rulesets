# Intended architecture components should be implemented

**Key:** `pythonarchitecture:S8464`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonarchitecture

**Clean Code Attribute:** MODULAR (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `architecture`, `architecture-deviation`

## Root Cause

This project has an intended architecture defined, which specifies high-level
  components and their allowed relationships. This might include specific
  directories that should exist in the codebase. This issue is being raised
  because a component declared in the intended architecture has no matching
  files or directories in the code.

### What is the potential impact?

  When intended components are not implemented, the architecture is incomplete.
  This may indicate that planned work has not been started, or that code has
  been removed or refactored without updating the architecture definition. Over
  time, unimplemented components can lead to confusion about the project’s
  intended structure, making it harder for developers to understand and follow
  the architectural vision.

## How To Fix

Either implement the missing component by creating the corresponding directory
  and files, or remove the component from the intended architecture definition
  if it is no longer needed.

#### Noncompliant code example

  If the intended architecture declares a component
  `./notifications`, but the directory does not exist or contains no
  files:

```

# notifications/ does not exist or is empty

```

#### Compliant solution

  The solution is to implement the missing component, or to remove it from the
  intended architecture if it is no longer required.

```

# notifications/notification_service.py

class NotificationService:
    # ...
    pass

```

## Introduction

This rule reports when a component defined in the intended architecture has no
  corresponding implementation in the codebase.
