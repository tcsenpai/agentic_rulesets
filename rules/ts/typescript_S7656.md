# Angular Pipes should implement PipeTransform interface

**Key:** `typescript:S7656`
**Type:** CODE_SMELL
**Severity:** BLOCKER
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: HIGH
- **MAINTAINABILITY**: BLOCKER

**Tags:** `angular`, `typescript`

## Root Cause

Angular Pipes are expected to implement the `PipeTransform` interface to ensure type safety and follow Angular conventions.

The `PipeTransform` interface defines the contract that all pipes must follow, requiring a `transform` method with proper
typing. Without this interface:

- 
TypeScript cannot verify that your pipe implements the required `transform` method correctly

- 
The pipe may not work as expected if the method signature is wrong

- 
Code becomes less maintainable and harder to understand

- 
You miss out on IDE support like autocompletion and error detection

Implementing `PipeTransform` makes your code more robust and follows Angular’s recommended patterns.

### What is the potential impact?

Without implementing `PipeTransform`, pipes may have incorrect method signatures leading to runtime errors. The code also becomes less
maintainable and loses TypeScript’s type checking benefits.

### How to fix?

Add `implements PipeTransform` to your pipe class and import the interface from `@angular/core`.

#### Non-compliant code example

```

@Pipe({ name: 'test' })
class Test { // Noncompliant
  transform(value: string) {}
}

```

#### Compliant code example

```

import { PipeTransform } from '@angular/core';

@Pipe({ name: 'test' })
class Test implements PipeTransform {
  transform(value: string) {}
}

```

### Documentation

- 
[Angular ESLint](https://github.com/angular-eslint/angular-eslint) - Rule [use-pipe-transform-interface](https://github.com/angular-eslint/angular-eslint/blob/main/packages/eslint-plugin/docs/rules/use-pipe-transform-interface.md)

- 
Angular Pipes Guide - [Official Angular documentation on creating and using pipes](https://angular.dev/guide/pipes)

- 
PipeTransform Interface - [API reference for the PipeTransform interface](https://angular.dev/api/core/PipeTransform)

## Introduction

This rule raises an issue when a class decorated with `@Pipe` does not implement the `PipeTransform` interface.
