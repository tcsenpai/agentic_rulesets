# Function call arguments should not start on new lines

**Key:** `typescript:S1472`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `suspicious`

## Root Cause

JavaScript will automatically insert semicolons when parsing the code so invalid sequences can be "fixed" to valid syntax. This behavior, called ["Automatic semicolon
insertion"](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Lexical_grammar#automatic_semicolon_insertion) or **ASI**, makes semicolons at the end of statements optional and attempts to make JavaScript more approachable and
convenient.

However, sometimes, relying on ASI can lead to unexpected results. ASI will only be triggered if a line break separates tokens that would otherwise
produce invalid syntax. JavaScript will not insert semicolons if the next token can be parsed as part of a valid structure.

In the case of function call arguments, they are allowed to be on a separate line. But, depending on the developer’s intent and, especially
when working with [IIFE](https://developer.mozilla.org/en-US/docs/Glossary/IIFE) (or any other design pattern using [Grouping operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Grouping)), it can lead to errors and most
likely *will* lead to questions for maintainers.

What was the initial intent of the developer?

1. 
Defining a function and then executing some unrelated code inside a closure?

2. 
Passing the second function as a parameter to the first one?

The first option will be the one chosen by the JavaScript interpreter.

```

const fn = function () {
  //...
}

(function () { // Noncompliant: function is passed as a parameter to fn
  //...
})();

```

By extension, and to improve readability, any kind of function call argument should not start on a new line.

```

// Define a function
const fn = function () {
  //...
}; // <-- semicolon added

// then execute some code inside a closure
(function () {
  //...
})();

```

Or

```

var fn = function () {
  //...
}(function () { // <-- start function call arguments on same line
  //...
})();

```

Similarly, [tagged templates](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals#tagged_templates)
allow for advanced forms of string interpolation by evaluating the tag as a function to call, passing the
template literal elements as arguments.

```

const foo = function() {
  return 'foo';
}

`bar`; // Noncompliant: `bar` passed as a parameter to function. foo is a string, not a function

```

Therefore, the rule also verifies that template literals don’t start on a separate line.

```

function foo() {  // <-- Use a function declaration
  return 'foo';
}

`bar`;

```

Or

```

const foo = function() {
  return 'foo';
}`bar`; // <-- start template literal on same line

```

## Resources

### Documentation

- 
MDN web docs - [Automatic
semicolon insertion](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Lexical_grammar#automatic_semicolon_insertion)

- 
MDN web docs - [Grouping
operator and automatic semicolon insertion](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Grouping#grouping_operator_and_automatic_semicolon_insertion)

- 
MDN web docs - [Tagged templates](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals#tagged_templates)
