# Regular expressions should not contain control characters

**Key:** `typescript:S6324`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `regex`, `type-dependent`

## Resources

### Documentation

- 
Wikipedia - [ASCII](https://en.wikipedia.org/wiki/ASCII)

- 
Wikipedia - [C0 and C1 control codes](https://en.wikipedia.org/wiki/C0_and_C1_control_codes#C0_controls)

- 
MDN web docs - [Character classes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions/Character_classes)

## Root Cause

Entries in the ASCII table below code 32 are known as control characters or non-printing characters. As they are not common in JavaScript strings,
using these invisible characters in regular expressions is most likely a mistake.

```

const pattern1 = /\x1a/;             // Noncompliant: 1a (23 base 10) is less than 32
const pattern2 = new RegExp('\x1a'); // Noncompliant: 1a (23 base 10) is less than 32

```

Instead, one should only match printable characters in regular expressions.

```

const pattern1 = /\x20/;
const pattern2 = new RegExp('\x20');

```
