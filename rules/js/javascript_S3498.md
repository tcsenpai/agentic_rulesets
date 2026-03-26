# Object literal shorthand syntax should be used

**Key:** `javascript:S3498`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `convention`, `es2015`

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [object-shorthand](https://eslint.org/docs/latest/rules/object-shorthand)

- 
MDN web docs - [Object initializer](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Object_initializer)

- 
MDN web docs - [Property
definitions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Object_initializer#property_definitions)

- 
MDN web docs - [Method
definitions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Object_initializer#method_definitions)

## Root Cause

In JavaScript, object shorthand syntax is a more concise way to define properties on objects. It was introduced to make object literals more
readable and expressive.

In the shorthand syntax, if a variable exists in the scope with the same name as the object key you’re defining, you can omit the key-value
pair and just write the variable name. The interpreter will automatically understand that the key and the variable are linked.

Using object shorthand syntax can make your code cleaner and easier to read. It can also reduce the chance of making errors, as you don’t
have to repeat yourself by writing the variable name twice.

```

let a = 1;

let myObj = {
  a : a,  // Noncompliant
  fun: function () {  // Noncompliant
    //...
  }
}

```

You can omit the property name and the colon if it is the same as the local variable name. Similarly, you can omit the `function`
keyword for method definitions.

```

let a = 1;

let myObj = {
  a,
  fun () {
    //...
  }
}

```
