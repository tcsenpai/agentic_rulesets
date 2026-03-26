# Initial values of parameters, caught exceptions, and loop variables should not be ignored

**Key:** `typescript:S1226`
**Type:** BUG
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **RELIABILITY**: LOW

## Resources

### Documentation

- 
MDN web docs - [Functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions)

- 
MDN web docs - [Catch binding](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch#catch_binding)

- 
MDN web docs - [`for...of`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...of)

- 
MDN web docs - [`for...in`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...in)

- 
Wikipedia - [Call by sharing](https://en.wikipedia.org/wiki/Evaluation_strategy#Call_by_sharing)

## Root Cause

Ignoring function parameters or overwriting them with a new value without reading them can lead to confusion and errors in the code. Developers
won’t be able to tell whether the original parameter or some temporary variable is being accessed without going through the whole function. It
may indicate that the function is not properly designed or that there is a mistake in the code.

Moreover, some developers might also expect assignments of function parameters to be visible to callers, which is not the case. Arguments are
always passed by value and never passed by reference. If a function reassigns a parameter, the value won’t change outside the function. It is
not possible to simulate an assignment on that variable in the caller’s scope. However, objects are passed by value to their reference ([passed by sharing](https://en.wikipedia.org/wiki/Evaluation_strategy#Call_by_sharing)), which means if the object’s properties are
mutated, the change will impact the outside of the function.

The same logic applies to caught exceptions and variable declarations inside `for...in` and `for...of` statements: their
initial values should not be ignored.

```

function myFunction(name, strings) {
  name = foo; // Noncompliant: initial value of 'name' is ignored

  for (let str of strings) {
    str = "";  // Noncompliant: initial value of 'str' is ignored
  }
}

```

Function parameters, caught exceptions, and variables initialized in `for...in` and `for...of`statements should be read at
least once before reassigning them. If they do not need to be read, the code should be refactored to avoid confusion.

```

function myFunction(name, strings) {
  const nameCopy = name;
  name = foo;

  for (let str of strings) {
    const strCopy = str;
    str = "";
  }
}

```

### Exceptions

There is a common pattern in JavaScript to overwrite certain parameters depending on other parameters that are optional. For example, a callback
is, by convention, always passed in the last position. If a parameter in a previous position was not passed, the callback will be passed in its
position instead.

Therefore, the rule ignores parameter reassignments that are inside an `if` statement block.

```

function myFunction(param, optionalParam, cb) {
  if (typeof optionalParam === 'function') {
    cb = optionalParam;
    optionalParam = {};
  }
}

```
