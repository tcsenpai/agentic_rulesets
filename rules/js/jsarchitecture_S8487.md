# Relationships should align with the interface design of the intended architecture

**Key:** `jsarchitecture:S8487`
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

Remove or refactor the deviating dependency. This may involve replacing the dependency with one
  that targets a component exposed as part of the interface, or moving code to appropriate modules.
  The exact solution depends on your project’s specific situation and the code deviating the
  intended architecture.

#### Noncompliant code example

  If the intended architecture defines `example/persistence` as a component whose
  interface does not include `example/persistence/internal`, then the following code
  example is noncompliant:

```

import { QueryBuilder } from 'example/persistence/internal/queryBuilder';

class ShowCustomersPanel extends Panel {

    queryBuilder = new QueryBuilder();

    getCustomers() {
        return this.queryBuilder.findAll();
    }
}

```

#### Compliant solution

A solution could be to use a component that is part of the interface instead.

```

import { CustomerRepository } from 'example/persistence/repositories/customerRepository';

class ShowCustomersPanel extends Panel {

    customerRepository = new CustomerRepository();

    getCustomers() {
        return this.customerRepository.findAll();
    }
}

```

## Introduction

This rule reports when a class depends on a component that is not accessible according to the
  interface design of the intended architecture.

## Root Cause

This project has an intended architecture defined, which includes high-level components and their
  allowed relationships. Components can define an interface that specifies which of their children
  are accessible from outside. This issue is being raised because a dependency in the code targets a
  component that is not part of its parent’s interface, which constitutes an architecture deviation.

### What is the potential impact?

  When code accesses components that are not part of their parent’s interface, it bypasses the
  intended encapsulation. As these deviations accumulate, the code becomes tightly coupled to
  internal implementation details, making the codebase harder to maintain and evolve.
