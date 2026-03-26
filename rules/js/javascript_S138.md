# Functions should not have too many lines of code

**Key:** `javascript:S138`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** FOCUSED (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `brain-overload`

## Root Cause

A function that grows too large tends to aggregate too many responsibilities.

Such functions inevitably become harder to understand and therefore harder to maintain.

Above a specific threshold, it is strongly advised to refactor into smaller functions which focus on well-defined tasks.

Those smaller functions will not only be easier to understand, but also probably easier to test.

### Exceptions

This rule ignores Immediately Invoked Function Expressions (IIFE), which are functions that are created and invoked without ever being assigned a
name.

```

(function () { // Ignored by this rule

  function open() {  // Classic function declaration; not ignored
    // ...
  }

  function read() {
    // ...
  }

  function readlines() {
    // ...
  }
})();

```

This rule also ignores React Functional Components, which are JavaScript functions named with a capital letter and returning a React element (JSX
syntax).

```

function Welcome() {
  const greeting = 'Hello, World!';

  // ...

  return (
    <div className="Welcome">
      <p>{greeting}</p>
    </div>
  );
}

```

## Parameters

### `max`
Maximum authorized lines in a function
- **Type:** INTEGER
- **Default:** `200`
