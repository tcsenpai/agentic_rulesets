# Relationships should align with the intended architecture

**Key:** `jsarchitecture:S7788`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** ALL
**Repository:** jsarchitecture

**Clean Code Attribute:** MODULAR (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `architecture`, `architecture-deviation`

## How To Fix

Remove or refactor the deviating dependency. This may involve replacing the dependency with an
  allowed one, moving code to appropriate files or directories, or introducing new abstractions. The
  exact solution depends on your project’s specific situation and the code deviating the intended
  architecture.

#### Noncompliant code example

  If the intended architecture prohibits files in directory `panels` to depend on files
  in `repos`, then the following code example is noncompliant:

```

// panels/ShowCustomersPanel.js

import { CustomerRepo } from '../repos/CustomerRepo.js';

export class ShowCustomersPanel {
  constructor() {
    this.customerRepo = ...;
    this.customers = this.customerRepo.findAll();
  }
}

```

#### Compliant solution

A solution could be to call into the service layer instead.

```

// panels/ShowCustomersPanel.js

import { CustomerService } from '../services/CustomerService.js';

export class ShowCustomersPanel {
  constructor() {
    this.customerService = ...;
    this.customers = this.customerService.getAllCustomers();
  }
}

```

## Introduction

This rule reports when a file depends on another file, deviating from the intended architecture.

## Root Cause

This project has an intended architecture defined, which includes high-level components and their
  allowed relationships. This issue is being raised because a dependency in the code is not allowed
  since it constitutes an architecture deviation.

### What is the potential impact?

  When code deviates from the intended architecture, it gradually erodes the project’s structure. As
  these deviations accumulate, the code becomes more complex and less consistent with the intent,
  making future development increasingly challenging.
