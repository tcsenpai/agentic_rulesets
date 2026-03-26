# "catch" clauses should do more than rethrow

**Key:** `javascript:S2737`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `clumsy`, `error-handling`, `finding`, `unused`

## Resources

### Documentation

- 
MDN web docs - [`try...catch`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch)

- 
MDN web docs - [`throw`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/throw)

## Root Cause

A `catch` clause that only rethrows the caught exception has the same effect as omitting the `catch` altogether and letting
it bubble up automatically.

```

try {
  doSomething();
} catch (ex) {  // Noncompliant
  throw ex;
}

```

Such clauses should either be removed or populated with the appropriate logic.

```

doSomething();

```

or

```

try {
  doSomething();
} catch (ex) {
  console.err(ex);
  throw ex;
}

```
