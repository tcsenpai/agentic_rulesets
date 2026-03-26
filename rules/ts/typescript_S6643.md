# Prototypes of builtin objects should not be modified

**Key:** `typescript:S6643`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

## Introduction

Prototypes of builtin objects should not be modified.

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-extend-native](https://eslint.org/docs/latest/rules/no-extend-native)

- 
MDN web docs - [Object prototypes](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Objects/Object_prototypes)

- 
MDN web docs - [`Object.defineProperty()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/defineProperty)

## Root Cause

By default, JavaScript allows you to modify native object prototypes, such as `Array`, `String`, `Object`, and so
on. This means you can add new properties or methods to native objects or override existing ones. While this flexibility can be useful in some
instances, it can lead to unexpected behavior, bugs, and compatibility issues.

The rule forbids extending or modifying native JavaScript objects or prototypes, as prototypes of builtin objects should not be modified
altogether.

```

Object.prototype.universe = 42;
Object.defineProperty(Array.prototype, "size", { value: 0 });

```
