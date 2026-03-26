# Architecture directive to move a component should be applied

**Key:** `pythonarchitecture:S8484`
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

## Introduction

This rule reports when there is an Architecture Directive to move a specific
  file to a different location.

## How To Fix

Move the indicated file to the target location specified in the issue message.
  Update all import statements and references that use the old location.

#### Noncompliant code example

  In this example, `tiger.py` exists in the
  `animals/cats` package, but an Architecture Directive requires it
  to be moved to `wildlife/felines`.

```

# animals/cats/tiger.py - Noncompliant - Move "tiger" to "wildlife.felines.tiger"

class Tiger:
    ...

# other.py
from animals.cats.tiger import Tiger

```

#### Compliant solution

  Move `tiger.py` to the package specified in the directive and
  update any import references.

```

# wildlife/felines/tiger.py

class Tiger:
    ...

# other.py
from wildlife.felines.tiger import Tiger

```

## Root Cause

This issue is being raised because a component is in the wrong location in the
  codebase, and an Architecture Directive has been created to move it.

  Architecture Directives are defined in the "Architecture" section of the
  project by an authorized user.

### What is the potential impact?

  Components placed in the wrong location add unnecessary complexity and make
  the architecture harder to understand. Moving them to their intended location
  improves cohesion, clarifies the structure, and makes future development
  easier by favoring local changes in the code.
