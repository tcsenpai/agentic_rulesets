# Unused assignments should be removed

**Key:** `typescript:S1854`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `cwe`, `unused`

## How To Fix

Remove the unnecessary assignment, then test the code to make sure that the right-hand side of a given assignment had no side effects (e.g. a
method that writes certain data to a file and returns the number of written bytes).

#### Noncompliant code example

```

function foo(y) {
  let x = 100; // Noncompliant: dead store
  x = 150;     // Noncompliant: dead store
  x = 200;
  return x + y;
}

```

#### Compliant solution

```

function foo(y) {
  let x = 200; // Compliant: no unnecessary assignment
  return x + y;
}

```

## Root Cause

Dead stores refer to assignments made to local variables that are subsequently never used or immediately overwritten. Such assignments are
unnecessary and don’t contribute to the functionality or clarity of the code. They may even negatively impact performance. Removing them
enhances code cleanliness and readability.
Even if the unnecessary operations do not do any harm in terms of the program’s correctness, they are - at best - a waste of computing
resources.

### Exceptions

The rule ignores

- 
Initializations to `-1`, `0`, `1`, `undefined`, `[]`, `{}`, `true`,
`false` and `""`.

- 
Variables that start with an underscore (e.g. `_unused`) are ignored.

- 
Assignment of `null` is ignored because it is sometimes used to help garbage collection

- 
Increment and decrement expressions are ignored because they are often used idiomatically instead of `x+1`

- 
This rule also ignores variables declared with object destructuring using rest syntax (used to exclude some properties from object)

```

let {a, b, ...rest} = obj;  // 'a' and 'b' are compliant
doSomething(rest);

let [x1, x2, x3] = arr;     // 'x1' is noncompliant, as omitting syntax can be used: "let [, x2, x3] = arr;"
doSomething(x2, x3);

```

## Resources

### Standards

- 
CWE - [CWE-563 - Assignment to Variable without Use ('Unused Variable')](https://cwe.mitre.org/data/definitions/563)

### Related rules

- 
[S1763](/organizations/kynesyslabs/rules?open=javascript%3AS1763&rule_key=javascript%3AS1763) - All code should be reachable

- 
[S2589](/organizations/kynesyslabs/rules?open=javascript%3AS2589&rule_key=javascript%3AS2589) - Boolean expressions should not be gratuitous

- 
[S3516](/organizations/kynesyslabs/rules?open=javascript%3AS3516&rule_key=javascript%3AS3516) - Function returns should not be invariant

- 
[S3626](/organizations/kynesyslabs/rules?open=javascript%3AS3626&rule_key=javascript%3AS3626) - Jump statements should not be redundant
