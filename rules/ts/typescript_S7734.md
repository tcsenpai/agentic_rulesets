# Default imports and exports should use the dedicated syntax

**Key:** `typescript:S7734`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `convention`, `es2015`

## Introduction

This rule raises an issue when using named import or export syntax to handle default values instead of the dedicated default syntax.

## Root Cause

JavaScript provides two ways to import and export default values: the dedicated default syntax and the named syntax with explicit
`default` naming.

The dedicated default syntax (`import foo from 'module'` and `export default foo`) is the conventional and recommended
approach because:

- 
It is more concise and readable

- 
It clearly indicates the intent to work with default values

- 
It follows established JavaScript conventions

- 
It reduces visual noise in import/export statements

Using the named syntax for defaults (`import {default as foo}` or `export {foo as default}`) is unnecessarily verbose and can
confuse developers who expect the standard default syntax.

### What is the potential impact?

Using non-standard syntax for default imports and exports reduces code readability and consistency. While this doesn’t cause runtime issues,
it can slow down code comprehension and make the codebase harder to maintain, especially for teams with varying JavaScript experience levels.

### How to fix?

Replace named import of default with dedicated default import syntax.

#### Non-compliant code example

```

import {default as foo} from 'module'; // Noncompliant

```

#### Compliant code example

```

import foo from 'module';

```

### Documentation

- 
[eslint-plugin-unicorn](https://github.com/sindresorhus/eslint-plugin-unicorn#readme) - Rule [no-named-default](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/HEAD/docs/rules/no-named-default.md)

- 
MDN - import statement - [Official documentation for
JavaScript import syntax including default imports](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import)

- 
MDN - export statement - [Official documentation for
JavaScript export syntax including default exports](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/export)
