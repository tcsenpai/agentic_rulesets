# Components and directives should not use the "inputs" metadata property

**Key:** `typescript:S7650`
**Type:** CODE_SMELL
**Severity:** BLOCKER
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: BLOCKER

**Tags:** `angular`, `style`

## Root Cause

Using the `inputs` metadata property makes code harder to read and maintain. The metadata approach lacks type safety and IDE support
compared to using `@Input()` decorators directly on class properties.

The `@Input()` decorator approach provides better:

- 
Type checking and IntelliSense support

- 
Code readability by keeping input definitions close to their properties

- 
Refactoring capabilities in modern IDEs

- 
Alignment with Angular’s recommended coding style

### What is the potential impact?

Using the metadata approach reduces code maintainability and developer productivity. It makes the codebase harder to understand and refactor,
especially in larger applications.

### How to fix?

Replace the `inputs` metadata property with `@Input()` decorators on class properties. This provides better type safety and
follows Angular’s style guide recommendations.

#### Non-compliant code example

```

@Component({
  inputs: ['name', 'id: userId'], // Noncompliant
  selector: 'app-user'
})
class UserComponent {
  name: string;
  userId: string;
}

```

#### Compliant code example

```

@Component({
  selector: 'app-user'
})
class UserComponent {
  @Input() name: string;
  @Input('userId') id: string;
}

```

### Documentation

- 
[Angular ESLint](https://github.com/angular-eslint/angular-eslint) - Rule [no-inputs-metadata-property](https://github.com/angular-eslint/angular-eslint/blob/main/packages/eslint-plugin/docs/rules/no-inputs-metadata-property.md)

- 
Angular Style Guide - Input and Output Properties - [Official Angular style guide recommendation
against using inputs metadata property](https://angular.dev/style-guide#style-05-12)

- 
Angular Input Decorator - [Documentation for the @Input() decorator](https://angular.dev/api/core/Input)

## Introduction

This rule raises an issue when the `inputs` metadata property is used in `@Component` or `@Directive`
decorators.
