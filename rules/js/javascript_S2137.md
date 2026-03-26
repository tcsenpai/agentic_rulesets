# Special identifiers should not be bound or assigned

**Key:** `javascript:S2137`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `pitfall`

## Resources

### Documentation

- 
MDN web docs - [Reserved words](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Lexical_grammar#reserved_words)

- 
MDN web docs - [Identifiers with special
meanings](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Lexical_grammar#identifiers_with_special_meanings)

- 
MDN web docs - [Global Objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects)

## Root Cause

JavaScript has special identifiers that, while not reserved, still should not be used as identifiers. They form the JavaScript standard built-in
objects and global properties. They are available in all environments. Some examples are:

- 
Global objects: `Object`, `Function`, `Error`, …​

- 
Global object function properties: `eval()`, `isNan()`, `parseFloat()`, `decodeURI()`, …​

- 
Global object value properties: `undefined`, `NaN`, `Infinity`

- 
Identifiers with special meanings: `arguments`

These words should not be bound or assigned, because doing so would overwrite the original definitions of these identifiers. What’s more,
assigning or binding some of these names will generate an error in JavaScript strict mode code.

### Noncompliant code example

```

eval = 17; // Noncompliant
arguments++; // Noncompliant
++eval; // Noncompliant
const obj = { set p(arguments) { } }; // Noncompliant
let eval; // Noncompliant
try { /* ... */ } catch (arguments) { } // Noncompliant
function x(eval) { /* ... */ } // Noncompliant
function arguments() { /* ... */ } // Noncompliant
const y = function eval() { /* ... */ }; // Noncompliant

function fun() {
  if (arguments.length == 0) { // Compliant
    // do something
  }
}

```

### Compliant solution

```

result = 17;
args++;
++result;
const obj = { set p(arg) { } };
let result;
try { /* ... */ } catch (args) { }
function x(arg) { /* ... */ }
function args() { /* ... */ }
const y = function fun() { /* ... */ };

function fun() {
  if (arguments.length == 0) {
    // do something
  }
}

```
