# "in" should not be used with primitive types

**Key:** `javascript:S3785`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

**Tags:** `type-dependent`

## Root Cause

In JavaScript, the `in` operator is primarily used to check if a property exists in an object or if an index exists in an array.
However, it is not suitable for use with primitive types such as numbers, strings, or booleans because they are not objects and do not have
properties.

If the right operand is of primitive type, the `in` operator raises a `TypeError`.

```

let x = "Foo";
"length" in x; // Noncompliant: TypeError
0 in x;        // Noncompliant: TypeError
"foobar" in x; // Noncompliant: TypeError

```

You should use the object equivalents of numbers, strings, or booleans if you really want to check property existence with the `in`
operator.

```

let x = new String("Foo");
"length" in x;    // true
0 in x;           // true
"foobar" in x;    // false

```

## Resources

### Documentation

- 
MDN web docs - [in operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/in)

- 
MDN web docs - [Primitive](https://developer.mozilla.org/en-US/docs/Glossary/Primitive)

- 
MDN web docs - [Number() constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/Number)

- 
MDN web docs - [String() constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/String)

- 
MDN web docs - [Boolean() constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean/Boolean)
