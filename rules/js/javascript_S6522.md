# Import variables should not be reassigned

**Key:** `javascript:S6522`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `bad-practice`, `confusing`, `es2015`

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-import-assign](https://eslint.org/docs/latest/rules/no-import-assign)

- 
MDN web docs - [import](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import)

- 
MDN web docs - [Module namespace
object](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import#module_namespace_object)

- 
MDN web docs - [Sealed
Objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/isSealed#description)

## Root Cause

Assigning a value to an import variable will cause a runtime error and will raise a compilation error in TypeScript.

### Named imports

When using named imports, the imported identifier is a *live binding* exported by another module. Live bindings can be updated or reassigned
by the exporting module, and the imported value would also change. The importing module cannot reassign it.

```

import { exportedObject } from 'module.js';
exportedObject = 'hello world!';   // Noncompliant: TypeError: Assignment to constant variable.

```

This rule will **not** raise an issue when a module mutates the imported object. Be aware that all other modules importing the same
value will observe the mutated value.

```

import { exportedObject } from 'module.js';
exportedObject.newAttribute = 'hello world!'; // exportedObject now contains newAttribute and can be seen from all other modules importing it

```

### Namespace and dynamic imports

This rule will raise an issue when modifying members of a [*module namespace
object*](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import#module_namespace_object). A module namespace object is a [sealed object](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/seal) that describes all exports from
a module.

This can be done using

- 
a namespace import

```

import * as module from 'module.js';
module.newObject = module.exportedObject; // Noncompliant: TypeError: Cannot add property readPath, object is not extensible

```

- 
the fulfillment value of a dynamic import.

```

import('module.js').then(module => {
  module.newObject = module.exportedObject; // Noncompliant: TypeError: Cannot add property readPath, object is not extensible
})

```

### Default imports

Default imports are live bindings to the `default` export. As with the other forms of `import` declarations, the importing
module cannot reassign it.

```

import module from 'module.js';
module = 'hello world!';   // Noncompliant: TypeError: Assignment to constant variable.

```

However, the object which `default` refers to is not a *live binding* and may still be mutated by importing modules.

```

import moduleDefault from 'module.js';
moduleDefault.newAttribute = 'hello world!'; // module.default now contains newAttribute and can be seen from all other modules importing it

```
