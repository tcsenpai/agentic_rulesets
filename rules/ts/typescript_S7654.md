# The "outputs" metadata property should not be used in Angular components and directives

**Key:** `typescript:S7654`
**Type:** CODE_SMELL
**Severity:** BLOCKER
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: BLOCKER

**Tags:** `angular`, `style`

## Root Cause

Using the `outputs` metadata property makes code harder to read and maintain compared to the `@Output()` decorator
approach.

The `@Output()` decorator provides several advantages:

- 
**Better readability**: Output properties are declared directly on class members

- 
**Type safety**: TypeScript can better validate output types

- 
**IDE support**: Better autocomplete and refactoring capabilities

- 
**Consistency**: Follows Angular’s recommended patterns

The Angular style guide specifically recommends avoiding the `outputs` metadata property in favor of the decorator approach.

### What is the potential impact?

Using the `outputs` metadata property reduces code maintainability and readability. It makes it harder for developers to understand
component interfaces and can lead to runtime errors that could be caught at compile time with proper typing.

### How to fix in Angular?

Replace the `outputs` metadata property with `@Output()` decorators on class members.

#### Non-compliant code example

```

@Component({
  outputs: ['valueChange'], // Noncompliant
  selector: 'app-counter'
})
class Counter {
  valueChange = new EventEmitter<number>();
}

```

#### Compliant code example

```

@Component({
  selector: 'app-counter'
})
class Counter {
  @Output() valueChange = new EventEmitter<number>();
}

```

For aliased outputs, use the alias parameter in the `@Output()` decorator.

#### Non-compliant code example

```

@Component({
  outputs: ['valueChange: onChange'], // Noncompliant
  selector: 'app-counter'
})
class Counter {
  valueChange = new EventEmitter<number>();
}

```

#### Compliant code example

```

@Component({
  selector: 'app-counter'
})
class Counter {
  @Output('onChange') valueChange = new EventEmitter<number>();
}

```

### Documentation

- 
[Angular ESLint](https://github.com/angular-eslint/angular-eslint) - Rule [no-outputs-metadata-property](https://github.com/angular-eslint/angular-eslint/blob/main/packages/eslint-plugin/docs/rules/no-outputs-metadata-property.md)

- 
Angular Style Guide - Decorate input and output properties - [Official Angular style guide
recommendation to use decorators instead of metadata properties](https://angular.dev/style-guide#style-05-12)

- 
Angular Output Decorator - [Official documentation for the @Output() decorator](https://angular.dev/api/core/Output)

## Introduction

This rule flags the use of the `outputs` metadata property in `@Component` and `@Directive` decorators.
