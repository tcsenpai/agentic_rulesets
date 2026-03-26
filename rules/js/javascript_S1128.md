# Unnecessary imports should be removed

**Key:** `javascript:S1128`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `es2015`, `type-dependent`, `unused`

## Root Cause

Unnecessary imports refer to importing modules, libraries, or dependencies that are not used or referenced anywhere in the code. These imports do
not contribute to the functionality of the application and only add extra weight to the JavaScript bundle, leading to potential performance and
maintainability issues.

```

import A from 'a'; // Noncompliant: The imported symbol 'A' isn't used
import { B1 } from 'b';

console.log(B1);

```

To mitigate the problems associated with unnecessary imports, you should regularly review and remove any imports that are not being used. Modern
JavaScript build tools and bundlers often provide features like tree shaking, which eliminates unused code during the bundling process, resulting in a
more optimized bundle size.

```

import { B1 } from 'b';

console.log(B1);

```

## Resources

### Documentation

- 
MDN web docs - [`import`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import)

### Related rules

- 
[S1481](/organizations/kynesyslabs/rules?open=javascript%3AS1481&rule_key=javascript%3AS1481) - Unused local variables and functions should be removed
