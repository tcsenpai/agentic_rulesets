# "for in" should not be used with iterables

**Key:** `javascript:S4139`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `type-dependent`

## Root Cause

If you have an iterable, such as an array, set, or list, your best option for looping through its values is the `for of` syntax. Use
`for in` and you’ll iterate the properties, rather than the values.

### Noncompliant code example

```

const arr = [4, 3, 2, 1];

for (let value in arr) {  // Noncompliant
  console.log(value);  // logs 0, 1, 2, 3
}

```

### Compliant solution

```

const arr = [4, 3, 2, 1];

for (let value of arr) {
  console.log(value);
}

```
