# Components, Directives, and Pipes should use standalone architecture

**Key:** `typescript:S7648`
**Type:** CODE_SMELL
**Severity:** BLOCKER
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: BLOCKER

**Tags:** `angular`

## Introduction

This rule raises an issue when a Component, Directive, or Pipe explicitly sets `standalone: false` in its decorator configuration.

## Root Cause

Angular’s standalone feature simplifies application architecture by eliminating the need for NgModules in many scenarios. Standalone
components, directives, and pipes can be used directly without being declared in an NgModule, making the codebase more modular and easier to
maintain.

When you explicitly set `standalone: false`, you’re opting out of this modern approach and forcing the use of the older
NgModule-based architecture. This creates unnecessary complexity and goes against Angular’s current best practices.

Standalone architecture offers several benefits:

- 
Reduced boilerplate code by eliminating NgModule declarations

- 
Better tree-shaking and smaller bundle sizes

- 
Simplified testing with fewer dependencies

- 
More intuitive component composition

- 
Easier migration path for future Angular versions

### What is the potential impact?

Using `standalone: false` unnecessarily increases application complexity and maintenance overhead. It forces developers to manage
NgModule declarations and imports, which can lead to circular dependencies and harder-to-debug issues. Additionally, it may result in larger bundle
sizes due to less effective tree-shaking.

### How to fix in Angular?

Remove the `standalone: false` property to use the default standalone behavior, or explicitly set it to `true`.

#### Non-compliant code example

```

@Component({
  standalone: false, // Noncompliant
  template: '<div>Hello</div>'
})
class MyComponent {}

```

#### Compliant code example

```

@Component({
  template: '<div>Hello</div>'
})
class MyComponent {}

// Or explicitly set to true
@Component({
  standalone: true,
  template: '<div>Hello</div>'
})
class MyComponent {}

```

For Directives, remove `standalone: false` to enable standalone architecture.

#### Non-compliant code example

```

@Directive({
  selector: '[myDirective]',
  standalone: false // Noncompliant
})
class MyDirective {}

```

#### Compliant code example

```

@Directive({
  selector: '[myDirective]'
})
class MyDirective {}

```

For Pipes, remove `standalone: false` to use standalone architecture.

#### Non-compliant code example

```

@Pipe({
  name: 'myPipe',
  standalone: false // Noncompliant
})
class MyPipe {}

```

#### Compliant code example

```

@Pipe({
  name: 'myPipe'
})
class MyPipe {}

```

### Documentation

- 
[Angular ESLint](https://github.com/angular-eslint/angular-eslint) - Rule [prefer-standalone](https://github.com/angular-eslint/angular-eslint/blob/main/packages/eslint-plugin/docs/rules/prefer-standalone.md)

- 
Angular Standalone Components Guide - [Official Angular documentation on standalone components
and their benefits](https://angular.dev/guide/components/importing)

- 
Angular Standalone APIs - [Comprehensive guide to Angular’s standalone APIs and
migration strategies](https://angular.dev/guide/standalone-components)
