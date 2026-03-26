# Architecture directive to move a component should be applied

**Key:** `jsarchitecture:S8484`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** ALL
**Repository:** jsarchitecture

**Clean Code Attribute:** MODULAR (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `architecture`, `architecture-directive`

## Root Cause

This issue is being raised because a component is in the wrong location in the codebase, and an
  Architecture Directive has been created to move it.

  Architecture Directives are defined in the "Architecture" section of the project by an authorized
  user.

### What is the potential impact?

  Components placed in the wrong location add unnecessary complexity and make the architecture
  harder to understand. Moving them to their intended location improves cohesion, clarifies the
  structure, and makes future development easier by favoring local changes in the code.

## Introduction

This rule reports when there is an Architecture Directive to move a specific file to a different
  location.

## How To Fix

Move the indicated file to the target location specified in the issue message. Update all import
  statements and references that use the old path.

#### Noncompliant code example

  In this example, `tiger.js` exists in the `animals/cats` folder, but an
  Architecture Directive requires it to be moved to `wildlife/felines`.

```

// animals/cats/tiger.js - Noncompliant - Move "tiger" to "wildlife/felines/tiger"

export class Tiger {
    // ...
}

// other.js
import { Tiger } from './animals/cats/tiger.js';

```

#### Compliant solution

  Move `tiger.js` to the folder specified in the directive and update any import
  references.

```

// wildlife/felines/tiger.js

export class Tiger {
    // ...
}

// other.js
import { Tiger } from './wildlife/felines/tiger.js';

```
