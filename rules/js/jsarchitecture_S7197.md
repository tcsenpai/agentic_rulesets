# Circular file imports should be resolved

**Key:** `jsarchitecture:S7197`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** DEPRECATED
**Language:** JavaScript
**Scope:** ALL
**Repository:** jsarchitecture

**Clean Code Attribute:** MODULAR (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: HIGH

## Introduction

This rule reports circular dependencies between source files, including indirect cycles spanning multiple files caused by circular imports.

## How To Fix

1.  **Refactor shared functionality**: If multiple files share similar functionality, consider moving that functionality to a separate
  module that both can import. This allows each file to depend on the shared module rather than on each other. 

  2.  **Use dependency inversion:** Instead of directly importing modules that create circular dependencies, use dependency inversion by
  passing necessary functions or objects as parameters. This breaks the circular reference and makes the code more modular and testable. 

  3.  **Split responsibilities**: Evaluate whether each file is handling too many responsibilities. If so, break them down into smaller,
  more focused modules. This reduces circular dependencies and ensures that your code is easier to manage and extend. 

#### Noncompliant code example

The following code contains a circular dependency: `order.js` → `customer.js` → `order.js`, and
`order.js` → `product.js` → `order.js`. Both cycles are connected through `order.js`, forming a tangle of
two cycles.

```

// order.js
import { Customer } from './customer.js';
import { Product } from './product.js';

export class Order {
    constructor() {
        this.customer = new Customer();
        this.products = [];
    }
}

// customer.js
import { Order } from './order.js';

export class Customer {
    constructor() {
        this.orders = [];
    }
}

// product.js
import { Order } from './order.js';

export class Product {
    constructor() {
        this.orders = [];
    }
}

```

#### Compliant solution

The issue can be resolved by refactoring the structure. Two service functions can replace the dependencies `customer.js` →
`order.js` and `product.js` → `order.js`.

```

// order.js
import { Customer } from './customer.js';
import { Product } from './product.js';

export class Order {
    constructor() {
        this.customer = new Customer();
        this.products = [];
    }
}

// customer.js
export class Customer { }

// product.js
export class Product { }

// orderService.js
export function getOrdersByCustomer(customer) {
    // Implementation to get orders by customer
}

export function getOrdersByProduct(product) {
    // Implementation to get orders by product
}

```

## Root Cause

Circular dependencies occur when two or more source files import each other, either directly or indirectly. This creates a dependency structure
that lacks a clear hierarchy, making the codebase harder to understand and maintain. Additionally, the order in which circular imports are resolved is
not guaranteed, which can lead to unpredictable behavior and runtime errors.

### What is the potential impact?

Circular dependencies increase the complexity of the code architecture, reducing readability, extensibility, and maintainability. As the project
grows, these dependencies can spread, further complicating the architecture and increasing technical debt. Over time, resolving these dependencies
becomes increasingly difficult.

## Resources

-  Wikipedia - [Acyclic dependencies principle](https://en.wikipedia.org/wiki/Acyclic_dependencies_principle) 

  -  STAN - [Acyclic dependencies principle](https://stan4j.com/advanced/adp/) 

  -  RSPEC - [[S7091](/organizations/kynesyslabs/rules?open=javascript%3AS7091&rule_key=javascript%3AS7091): Circular dependencies
  between classes across package boundaries should be resolved](None)
