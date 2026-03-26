# Module should not import itself

**Key:** `javascript:S7060`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** MODULAR (ADAPTABLE)

## Impacts

- **RELIABILITY**: MEDIUM
- **MAINTAINABILITY**: MEDIUM

## Resources

### Documentation

- 
[eslint-plugin-import](https://github.com/import-js/eslint-plugin-import) - Rule [no-self-import](https://github.com/import-js/eslint-plugin-import/blob/HEAD/docs/rules/no-self-import.md)

- 
MDN web docs - [Modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)

- 
MDN web docs - [import](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import)

- 
Node.js docs - [Node.js require](https://nodejs.org/api/modules.html#requireid)

## Root Cause

When a module imports itself it has no effect. This means that the import statement does nothing useful and serves no purpose. This can happen
during refactoring or when a developer mistakenly imports the module itself.

To fix the problem remove the self-import statement.

```

// file: foo.js
import foo from './foo'; // Noncompliant

const foo = require('./foo'); // Noncompliant

```

```

// file: index.js
import index from '.'; // Noncompliant

const index = require('.'); // Noncompliant

```
