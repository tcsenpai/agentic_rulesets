# Relationships should align with the interface design of the intended architecture

**Key:** `pythonarchitecture:S8487`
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

## How To Fix

Remove or refactor the deviating dependency. This may involve replacing the
  dependency with one that targets a component exposed as part of the interface,
  or moving code to appropriate classes or packages. The exact solution depends
  on your project’s specific situation and the code deviating the intended
  architecture.

#### Noncompliant code example

  If the intended architecture defines `example.persistence` as a
  component whose interface does not include
  `example.persistence.internal`, then the following code example is
  noncompliant:

```

from example.persistence.internal.query_builder import QueryBuilder

class ShowCustomersPanel(Panel):

    def get_customers(self):
        query_builder = QueryBuilder()
        return query_builder.find_all()

```

#### Compliant solution

  A solution could be to use a component that is part of the interface instead.

```

from example.persistence.repositories.customer_repository import CustomerRepository

class ShowCustomersPanel(Panel):

    def get_customers(self):
        customer_repository = CustomerRepository()
        return customer_repository.find_all()

```

## Root Cause

This project has an intended architecture defined, which includes high-level
  components and their allowed relationships. Components can define an interface
  that specifies which of their children are accessible from outside. This issue
  is being raised because a dependency in the code targets a component that is
  not part of its parent’s interface, which constitutes an architecture
  deviation.

### What is the potential impact?

  When code accesses components that are not part of their parent’s interface,
  it bypasses the intended encapsulation. As these deviations accumulate, the
  code becomes tightly coupled to internal implementation details, making the
  codebase harder to maintain and evolve.

## Introduction

This rule reports when a class depends on a component that is not accessible
  according to the interface design of the intended architecture.
