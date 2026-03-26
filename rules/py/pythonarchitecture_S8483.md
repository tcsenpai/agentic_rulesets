# Architecture directive to rename a component should be applied

**Key:** `pythonarchitecture:S8483`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonarchitecture

**Clean Code Attribute:** MODULAR (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `architecture`, `architecture-directive`

## How To Fix

Rename the file to the name specified in the directive and update all import
  references accordingly.

#### Noncompliant code example

  The following module is named `user_manager.py`, but an
  Architecture Directive specifies it should be renamed to
  `user_service.py`.

```

# user_manager.py  # Noncompliant
def find_by_id(id): ...
def save(user): ...

```

#### Compliant solution

  Rename the module as specified in the directive and update all its import
  references.

```

# user_service.py
def find_by_id(id): ...
def save(user): ...

```

## Introduction

This rule reports when there is an Architecture Directive to rename a file.

## Root Cause

This issue is being raised because a file still has its old name, and an
  Architecture Directive has been created to rename it.

  Architecture Directives are defined in the "Architecture" section of the
  project by an authorized user.

### What is the potential impact?

  Outdated names in the architecture create confusion and make the codebase
  harder to understand and maintain. Applying the rename keeps the code aligned
  with the intended architecture and improves clarity for all developers.
