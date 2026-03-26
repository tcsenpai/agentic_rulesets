# Imports from the same module should be merged

**Key:** `typescript:S3863`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `es2015`

## Root Cause

Having the same module imported multiple times can affect code readability and maintainability. It makes hard to identify which modules are being
used.

```

import { B1 } from 'b';
import { B2 } from 'b'; // Noncompliant: there is already an import from module 'b'.

```

Instead, one should consolidate the imports from the same module into a single statement. By consolidating all imports from the same module in a
single `import` statement, the code becomes more concise and easier to read, as there is only one import statement to keep track of.
Additionally, it can make it easier to identify which modules are used in the code.

```

import { B1, B2 } from 'b';

```

## Resources

### Documentation

- 
[eslint-plugin-import](https://github.com/import-js/eslint-plugin-import) - Rule [no-duplicates](https://github.com/import-js/eslint-plugin-import/blob/HEAD/docs/rules/no-duplicates.md)

- 
MDN web docs - [`import`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import)

- 
MDN web docs - [JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
