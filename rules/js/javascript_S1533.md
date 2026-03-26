# Wrapper objects should not be used for primitive types

**Key:** `javascript:S1533`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `pitfall`

## Root Cause

The JavaScript wrapper objects `Number`, `String`, and `Boolean` provide a way to work with their respective
primitive types (`number`, `string` and `boolean`) as objects.

Using wrapper can lead to unexpected behavior due to the differences in how they are compared and used in operations compared to primitive types.
It can also lead to unnecessary memory allocation and slower code execution.

```

let x = new Number("0"); // Noncompliant: x is an object, not a primitive
if (x) {
  alert('hi');  // Shows 'hi'.
}

```

Remove the `new` keyword to get the primitive value instead of a wrapper object.

```

let x = Number("0");
if (x) {
  alert('hi');
}

```

However, it is generally recommended to use primitive types directly instead of wrapper objects, which makes the code more consistent and easier to
understand.

```

let x = 0;
if (x) {
  alert('hi');
}

```

## Resources

### Documentation

- 
MDN web docs - [Primitive](https://developer.mozilla.org/en-US/docs/Glossary/Primitive)

- 
MDN web docs - [` Number()` 
constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/Number)

- 
MDN web docs - [` String()` 
constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/String)

- 
MDN web docs - [`Boolean()`
constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean/Boolean)
