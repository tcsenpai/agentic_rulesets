# Octal values should not be used

**Key:** `typescript:S1314`
**Type:** CODE_SMELL
**Severity:** BLOCKER
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: BLOCKER

**Tags:** `pitfall`

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-octal](https://eslint.org/docs/latest/rules/no-octal)

- 
MDN web docs - [Octal numbers](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Numbers_and_dates#octal_numbers)

- 
MDN web docs - [SyntaxError: "0"-prefixed octal
literals are deprecated](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Deprecated_octal)

- 
MDN web docs - [Strict mode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Strict_mode)

## Root Cause

Integer literals starting with a zero are octal rather than decimal values. While using octal values is fully supported, most developers do not
have experience with them. They may not recognize octal values as such, mistaking them instead for decimal values.

Additionally, these literals will throw SyntaxError in strict mode. 0-prefixed octal literals have been deprecated since ECMAScript 5 and should
not be used in modern JavaScript code.

```

const myNumber = 010; // Noncompliant: Deprecated format

```

Use decimal syntax when possible as it is more readable.

```

const myNumber = 8;

```

If octal notation is required, use the standard syntax: a leading zero followed by a lowercase or uppercase Latin letter "O" (`0o` or
`0O`).

```

const myNumber = 0o10;

```
