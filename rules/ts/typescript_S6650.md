# Renaming import, export, and destructuring assignments should not be to the same name

**Key:** `typescript:S6650`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-useless-rename](https://eslint.org/docs/latest/rules/no-useless-rename)

- 
MDN web docs - [import](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import)

- 
MDN web docs - [export](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/export)

- 
MDN web docs - [Destructuring
assignment](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Destructuring_assignment)

## Root Cause

Renaming imports, exports, or destructuring assignments to the same name is redundant and can be safely removed. You may accidentally end up with
such code if you do a refactoring and change the local name in several places.

```

import { foo as foo } from "bar";
export { foo as foo };
let { foo: foo } = bar;

```

Fix your code to remove the unnecessary renaming.

```

import { foo } from "bar";
export { foo };
let { foo } = bar;

```
