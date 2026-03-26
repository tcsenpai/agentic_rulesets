# Empty Angular lifecycle methods should be removed

**Key:** `typescript:S7647`
**Type:** CODE_SMELL
**Severity:** BLOCKER
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: BLOCKER

**Tags:** `angular`, `unused`

## Introduction

This rule raises an issue when an Angular lifecycle method is declared but has an empty body with no implementation.

## Root Cause

Empty lifecycle methods in Angular components, directives, and services serve no purpose and create unnecessary code clutter. These methods are
typically created when implementing lifecycle interfaces like `OnInit`, `OnDestroy`, or `AfterViewInit`, but then
left without any implementation.

Empty lifecycle methods can:

- 
Make the codebase harder to read and maintain

- 
Suggest incomplete or forgotten implementation

- 
Add unnecessary overhead during Angular’s change detection cycle

- 
Confuse other developers about the intended functionality

Angular will call these methods during the component lifecycle even when they’re empty, which means they consume processing time without
providing any value.

### What is the potential impact?

While empty lifecycle methods don’t cause runtime errors, they negatively impact code maintainability and can slightly affect performance due
to unnecessary method calls during Angular’s lifecycle execution.

### How to fix in Angular?

Remove the empty lifecycle method entirely. If you don’t need to implement the lifecycle hook, simply don’t declare the method.

#### Non-compliant code example

```

@Component()
class MyComponent implements OnInit {
  ngOnInit() {} // Noncompliant
}

```

#### Compliant code example

```

@Component()
class MyComponent {
  // No ngOnInit method needed if there's no implementation
}

```

If you plan to implement the method later, add a TODO comment or implement the actual logic immediately.

#### Non-compliant code example

```

@Component()
class MyComponent implements OnDestroy {
  ngOnDestroy() {} // Noncompliant
}

```

#### Compliant code example

```

@Component()
class MyComponent implements OnDestroy {
  ngOnDestroy() {
    // Clean up subscriptions
    this.subscription.unsubscribe();
  }
}

```

### Documentation

- 
[Angular ESLint](https://github.com/angular-eslint/angular-eslint) - Rule [no-empty-lifecycle-method](https://github.com/angular-eslint/angular-eslint/blob/main/packages/eslint-plugin/docs/rules/no-empty-lifecycle-method.md)

- 
Angular Lifecycle Hooks - [Official Angular documentation on lifecycle hooks and their
usage](https://angular.dev/guide/components/lifecycle)

- 
Angular Component Lifecycle - [Guide to Angular components and their lifecycle methods](https://angular.dev/guide/components)
