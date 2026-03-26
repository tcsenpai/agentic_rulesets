# Nested code blocks should not be used

**Key:** `typescript:S1199`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `bad-practice`

## Root Cause

Nested code blocks can be used to create a new scope: variables declared within that block cannot be accessed from the outside,
and their lifetime end at the end of the block. However, this only happens when you use ES6 `let` or `const` keywords,
a class declaration or a function declaration (in strict mode). Otherwise, the nested block is redundant and should be removed.

### Exceptions

The rule does not apply to the following cases:

- 
Block statements containing variable declarations using `let` or `const` keywords or class declarations are not redundant as
they create a new scope.

```

{
    let x = 1;
}

```

- 
The same applies to function declarations in [strict mode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Strict_mode)

```

"use strict";
{
    function foo() {}
}

```

- 
The rule also does not apply to the blocks that are part of the [control
flow](https://developer.mozilla.org/en-US/docs/Glossary/Control_flow).

```

if (condition) {
    doSomething();
}

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-lone-blocks](https://eslint.org/docs/latest/rules/no-lone-blocks)

- 
Wikipedia - [Single Responsibility Principle](https://en.wikipedia.org/wiki/Single-responsibility_principle)

- 
MDN web docs -  [block statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/block)

- 
MDN web docs -  [var](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/var)

- 
MDN web docs -  [let](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let)

- 
MDN web docs -  [const](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const)

- 
MDN web docs -  [class declaration](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/class)

- 
MDN web docs -  [function declaration](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function)

- 
MDN web docs -  [strict mode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Strict_mode)

## How To Fix

The nested code blocks should be extracted into separate methods.

#### Noncompliant code example

```

{   // Noncompliant: redundant code block
    var foo = bar();
}

if (condition) {
    doSomething();
    {   // Noncompliant: redundant code block
        doOtherStuff();
    }
}

```

#### Compliant solution

```

var foo = bar();

if (condition) {
    doSomething();
    doOtherStuff();
}

```
