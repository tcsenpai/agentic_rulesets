# Architecture directive to rename a component should be applied

**Key:** `tsarchitecture:S8483`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** ALL
**Repository:** tsarchitecture

**Clean Code Attribute:** MODULAR (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `architecture`, `architecture-directive`

## How To Fix

Rename the file to the name specified in the directive and update all import references
  accordingly.

#### Noncompliant code example

  The following file is named `userManager.js`, but an Architecture Directive specifies
  it should be renamed to `userService.js`.

```

// userManager.js  // Noncompliant
export function findById(id) { ... }
export function save(user) { ... }

```

#### Compliant solution

Rename the file as specified in the directive and update all its import references.

```

// userService.js
export function findById(id) { ... }
export function save(user) { ... }

```

## Introduction

This rule reports when there is an Architecture Directive to rename a file.

## Root Cause

This issue is being raised because a file still has its old name, and an Architecture Directive
  has been created to rename it.

  Architecture Directives are defined in the "Architecture" section of the project by an authorized
  user.

### What is the potential impact?

  Outdated names in the architecture create confusion and make the codebase harder to understand and
  maintain. Applying the rename keeps the code aligned with the intended architecture and improves
  clarity for all developers.
