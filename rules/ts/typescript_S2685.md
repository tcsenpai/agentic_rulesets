# "arguments.caller" and "arguments.callee" should not be used

**Key:** `typescript:S2685`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `obsolete`

## Root Cause

In JavaScript, `arguments` is a built-in array-like object automatically available within the scope of all non-arrow functions. It
allows you to access the arguments the function was called with, even if the number of arguments passed during the function call does not match the
number declared in the function signature. `arguments` has entries for each argument, with the first entry’s index at
`0`.

The arguments object has two deprecated properties called `arguments.caller` and `arguments.callee`, which were used to refer
to functions involved in the function invocation chain:

- 
The `arguments.callee` property contains the currently executing function that the arguments belong to.

- 
The `arguments.caller` property returns the function that invoked the currently executing function. It was replaced by
`Function.prototype.caller`, which provides the same functionality.

Both `arguments.caller` and `arguments.callee` are non-standard, deprecated, and leak stack information, which poses security
risks and severely limits the possibility of optimizations.

Accessing `arguments.callee`, `Function.prototype.caller` and `Function.prototype.arguments`  in strict mode will
throw a `TypeError`.

```

function whoCalled() {
   if (arguments.caller == null)   //Noncompliant
      console.log('I was called from the global scope.');
   else
      console.log(arguments.caller + ' called me!');  // Noncompliant

  console.log(whoCalled.caller);  // Noncompliant
  console.log(whoCalled.arguments);  // Noncompliant
}

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-caller](https://eslint.org/docs/latest/rules/no-caller)

- 
MDN web docs - [The arguments object](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments)

- 
MDN web docs - [arguments.callee](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments/callee#description)

- 
MDN web docs - [Function.prototype.caller](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/caller)

- 
MDN web docs - [Function.prototype.arguments](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/arguments)

- 
MDN web docs - [ReferenceError:
deprecated caller or arguments usage](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Deprecated_caller_or_arguments_usage)
