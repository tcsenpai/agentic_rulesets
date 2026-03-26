# Use Object.hasOwn static method instead of hasOwnProperty

**Key:** `javascript:S6653`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `es2022`

## Root Cause

The `Object.hasOwn()` method was introduced in ES2022 as a replacement for the more verbose
`Object.prototype.hasOwnProperty.call()`. These methods return `true` if the specified property of an object exists as its
*own* property. If the property is only available further down the prototype chain or does not exist at all - the methods return
`false`.

If you are still using the old method - replace it with a simpler and more concise alternative.

You should also avoid calling the `obj.hasOwnProperty()` method directly, without using `Object.prototype` as a source. This
can lead to a runtime error if `obj.prototype` is `null` and therefore `obj.hasOwnProperty` is undefined. The static
method `Object.hasOwn()`  does not depend on the `obj.prototype` and is therefore safe to use in such cases.

```

Object.prototype.hasOwnProperty.call(obj, "propertyName"); // Noncompliant
Object.hasOwnProperty.call(obj, "propertyName"); // Noncompliant
({}).hasOwnProperty.call(obj, "propertyName"); // Noncompliant

```

To fix the code replace `hasOwnProperty()` with `Object.hasOwn()`

```

Object.hasOwn(obj, "propertyName");

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [prefer-object-has-own](https://eslint.org/docs/latest/rules/prefer-object-has-own)

- 
MDN web docs - [Object.hasOwn()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/hasOwn)

- 
MDN web docs - [Object.prototype.hasOwnProperty()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/hasOwnProperty)
