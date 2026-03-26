# Variable, property and parameter names should comply with a naming convention

**Key:** `typescript:S117`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** IDENTIFIABLE (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `convention`

## Resources

### Documentation

- 
MDN web docs - [Guidelines for
writing JavaScript code: Variable names](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Writing_style_guide/Code_style_guide/JavaScript#variable_names)

- 
Wikipedia - [Naming Convention (programming)](https://en.wikipedia.org/wiki/Naming_convention_(programming))

### Related rules

- 
[S100](/organizations/kynesyslabs/rules?open=javascript%3AS100&rule_key=javascript%3AS100) - Function and method names should comply with a naming convention

- 
[S101](/organizations/kynesyslabs/rules?open=javascript%3AS101&rule_key=javascript%3AS101) - Class names should comply with a naming convention

## How To Fix

First, familiarize yourself with the particular naming convention of the project
in question.
Then, update the name to match the convention, as well as all
usages of the name.
For many IDEs, you can use built-in renaming and refactoring features to update
all usages at once.

#### Noncompliant code example

With the default regular expression `^[_$A-Za-z][$A-Za-z0-9]*$|^[_$A-Z][_$A-Z0-9]+$`:

```

const foo_bar = 1; // Noncompliant
const baz_ = 2; // Noncompliant

```

#### Compliant solution

```

const fooBar = 1;
const _baz = 2;

```

## Introduction

Variables, properties, and parameters should be named consistently to communicate intent and improve
maintainability.
Rename your variable, property, or parameter to follow your project’s naming convention to address this
issue.

## Root Cause

A naming convention in software development is a set of guidelines for naming code elements like variables, functions, and classes.

Variables, properties, and parameters hold the meaning of the written code. Their names should be meaningful and follow a consistent and easily
recognizable pattern.

Adhering to a consistent naming convention helps to make the code more readable and understandable, which makes it easier to maintain and debug.
It also ensures consistency in the code, especially when multiple developers are working on the same project.

This rule checks that variable, property, and parameter names match a provided regular expression.

### What is the potential impact?

Inconsistent naming of variables, properties, and parameters can lead to several issues in your code:

- 
**Reduced Readability**: Inconsistent variable, property, and parameter names make the code harder to read and understand; consequently,
it is more difficult to identify the purpose of each variable, spot errors, or comprehend the logic.

- 
**Difficulty in Identifying Variables**: The variables, properties, and parameters that don’t adhere to a standard naming
convention are challenging to identify; thus, the coding process slows down, especially when dealing with a large codebase.

- 
**Increased Risk of Errors**: Inconsistent or unclear variable, property, and parameter names lead to misunderstandings about what the
variable represents. This ambiguity leads to incorrect assumptions and, consequently, bugs in the code.

- 
**Collaboration Difficulties**: In a team setting, inconsistent naming conventions lead to confusion and miscommunication among team
members.

- 
**Difficulty in Code Maintenance**: Inconsistent naming leads to an inconsistent codebase. The code is difficult to understand, and
making changes feels like refactoring constantly, as you face different naming methods. Ultimately, it makes the codebase harder to maintain.

In summary, not adhering to a naming convention for variables, properties, and parameters can lead to confusion, errors, and inefficiencies, making
the code harder to read, understand, and maintain.

## Parameters

### `format`
Regular expression used to check the names against.
- **Type:** STRING
- **Default:** `^[_$A-Za-z][$A-Za-z0-9]*$|^[_$A-Z][_$A-Z0-9]+$`
