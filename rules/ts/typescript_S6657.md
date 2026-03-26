# Octal escape sequences should not be used

**Key:** `typescript:S6657`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-octal-escape](https://eslint.org/docs/latest/rules/no-octal-escape)

- 
MDN web docs - [String literals](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types#string_literals)

- 
MDN web docs - [SyntaxError: Octal escape sequences
are deprecated](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Deprecated_octal)

## Root Cause

Octal escape sequences in string literals have been deprecated since ECMAScript 5 and should not be used in modern JavaScript code.

Many developers may not have experience with this format and may confuse it with the decimal notation.

```

let message = "Copyright \251"; // Noncompliant

```

The better way to insert special characters is to use Unicode or hexadecimal escape sequences.

```

let message1 = "Copyright \u00A9";  // unicode
let message2 = "Copyright \xA9";    // hexadecimal

```
