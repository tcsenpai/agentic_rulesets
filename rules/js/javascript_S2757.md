# Non-existent operators '=+', '=-' and '=!' should not be used

**Key:** `javascript:S2757`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

## Root Cause

Using operator pairs (`=+`, `=-`, or `=!`) that look like reversed single operators (`+=`,
`-=` or `!=`) is confusing. They compile and run but do not produce the same result as their mirrored counterpart.

```

let target =-5;
let num = 3;

target =- num;  // Noncompliant: target = -3. Is that the expected behavior?
target =+ num; // Noncompliant: target = 3

```

This rule raises an issue when `=+`, `=-`, or `=!` are used without any space between the operators and when there
is at least one whitespace after.

Replace the operators with a single one if that is the intention

```

let target =-5;
let num = 3;

target -= num;  // target = -8

```

Or fix the spacing to avoid confusion

```

let target =-5;
let num = 3;

target = - num;  // target = -3

```
