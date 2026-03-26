# Array-mutating methods should not be used misleadingly

**Key:** `typescript:S4043`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `type-dependent`

## Root Cause

In JavaScript, some `Array` methods do not mutate the existing array that the method was called on, but instead return a new array.
Other methods mutate the array, and their return value differs depending on the method.

`reverse` and `sort` are mutating methods and, in addition, return the altered version. This rule raises an issue when the
return values of these methods are assigned, which could lead maintainers to overlook the fact that the original array has been modified.

```

const reversed = a.reverse(); // Noncompliant: mutating method, no need to assign return value
const sorted = b.sort(); // Noncompliant: mutating method, no need to assign return value

```

Remove the assignment, so that the intent of mutating the original array is clear.

```

a.reverse();
b.sort();

```

Or use non-mutating alternatives `toReversed` and `toSorted`.

```

const reversed = a.toReversed();
const sorted = b.toSorted();

```

Alternatively, change a mutating method into a non-mutating alternative using the spread syntax (`…​`).

```

const reversed = [...a].reverse();
const sorted = [...b].sort();

```

Or `slice()` to create a copy first.

```

const reversed = a.slice().reverse();
const sorted = b.slice().sort();

```

## Resources

### Documentation

- 
MDN web docs - [Array copying
methods and mutating methods](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array#copying_methods_and_mutating_methods)

- 
MDN web docs - [Array.prototype.reverse()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/reverse)

- 
MDN web docs - [Array.prototype.sort()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort)

- 
MDN web docs - [Array.prototype.toReversed()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/toReversed)

- 
MDN web docs - [Array.prototype.toSorted()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/toSorted)

- 
MDN web docs - [Spread syntax
(`...`)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Spread_syntax)

- 
MDN web docs - [Array.prototype.slice()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/slice)
