# Control flow statements "if", "for", "while", "switch" and "try" should not be nested too deeply

**Key:** `javascript:S134`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** FOCUSED (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `brain-overload`

## How To Fix

The following example demonstrates the behavior of the rule with the default threshold of 3 levels of nesting
and one of the potential ways to fix the code smell by introducing guard clauses:

#### Noncompliant code example

```

if (condition1) {                  // Compliant - depth = 1
  /* ... */
  if (condition2) {                // Compliant - depth = 2
    /* ... */
    for (let i = 0; i < 10; i++) {  // Compliant - depth = 3
      /* ... */
      if (condition4) {            // Noncompliant - depth = 4, which exceeds the limit
        if (condition5) {          // Depth = 5, exceeding the limit, but issues are only reported on depth = 4
          /* ... */
        }
        return;
      }
    }
  }
}

```

#### Compliant solution

```

if (!condition1) {
  return;
}
/* ... */
if (!condition2) {
  return;
}
for (let i = 0; i < 10; i++) {
  /* ... */
  if (condition4) {
    if (condition5) {
      /* ... */
    }
    return;
  }
}

```

## Resources

- 
[Guard clauses in programming](https://en.wikipedia.org/wiki/Guard_(computer_science)) - one of the approaches to reducing the depth of
nesting

## Root Cause

Nested control flow statements such as `if`, `for`, `while`, `switch`, and `try` are often
key ingredients in creating
what’s known as "Spaghetti code". This code smell can make your program difficult to understand and maintain.

When numerous control structures are placed inside one another, the code becomes a tangled, complex web.
This significantly reduces the code’s readability and maintainability, and it also complicates the testing process.

## Parameters

### `maximumNestingLevel`
Maximum allowed "if/for/while/switch/try" statements nesting depth
- **Type:** INTEGER
- **Default:** `3`
