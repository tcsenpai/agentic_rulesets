# Imports should not use absolute paths

**Key:** `javascript:S6859`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** MODULAR (ADAPTABLE)

## Impacts

- **RELIABILITY**: LOW
- **MAINTAINABILITY**: HIGH

**Tags:** `paths`, `pitfall`

## How To Fix

Replace the absolute path with one that is relative to your current file.

#### Noncompliant code example

```

import { foo } from '/home/project/api/bar.js';

```

#### Compliant solution

```

import { foo } from '../api/bar.js';

```

## Resources

### Documentation

- 
[eslint-plugin-import](https://github.com/import-js/eslint-plugin-import) - Rule [no-absolute-path](https://github.com/import-js/eslint-plugin-import/blob/HEAD/docs/rules/no-absolute-path.md)

- 
MDN web docs - [import](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import)

- 
Node.js docs - [ECMAScript modules](https://nodejs.org/api/esm.html)

## Root Cause

In Node.js, it’s possible to import modules by specifying an absolute path, such as `/lib/foo/bar.js`. However, this approach can
limit the portability of your code, as it becomes tied to your computer’s file system. This could potentially lead to problems when the code is
distributed, for instance, via NPM packages. Therefore, it’s advisable to use relative paths or module names for importing modules to enhance
the portability and compatibility of your code across different systems.
