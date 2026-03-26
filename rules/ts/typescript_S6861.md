# Mutable variables should not be exported

**Key:** `typescript:S6861`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** MODULAR (ADAPTABLE)

## Impacts

- **RELIABILITY**: MEDIUM
- **MAINTAINABILITY**: HIGH

## How To Fix

If the value of the variable does not need to change, you can declare it as a constant using the `const` keyword. Alternatively, if you
have a group of related variables that need to be mutable, consider using a class to encapsulate them. You can then export an instance of the class,
or a factory function that creates instances of the class.

#### Noncompliant code example

```

let mutableVar = "initial value";

export { mutableVar }; // Noncompliant

```

#### Compliant solution

```

const immutableVar = "constant value";
export { immutableVar };

```

or

```

class MyClass {
  constructor() {
    this.mutableVar = "initial value";
  }
}

export function createMyClass() {
  return new MyClass();
}

```

## Root Cause

In JavaScript, a mutable variable is one whose value can be changed after it has been initially set. This is in contrast to immutable variables,
whose values cannot be changed once they are set.

Exporting mutable variables can lead to unpredictable behavior and bugs in your code. This is because any module that imports the variable can
change its value. If multiple modules import and change the value of the same variable, it can become difficult to track what the current value of the
variable is and which module changed it last.

## Resources

### Documentation

- 
[eslint-plugin-import](https://github.com/import-js/eslint-plugin-import) - Rule [no-mutable-exports](https://github.com/import-js/eslint-plugin-import/blob/HEAD/docs/rules/no-mutable-exports.md)

- 
MDN web docs - [let](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let)

- 
MDN web docs - [const](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const)

- 
MDN web docs - [Mutable](https://developer.mozilla.org/en-US/docs/Glossary/Mutable)

- 
MDN web docs - [Immutable](https://developer.mozilla.org/en-US/docs/Glossary/Immutable)
