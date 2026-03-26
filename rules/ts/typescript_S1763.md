# All code should be reachable

**Key:** `typescript:S1763`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `cwe`, `unused`

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-unreachable](https://eslint.org/docs/latest/rules/no-unreachable)

- 
MDN web docs - [`return`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/return)

- 
MDN web docs - [`break`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/break)

- 
MDN web docs - [`throw`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/throw)

- 
MDN web docs - [`continue`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/continue)

- 
MDN web docs - [Warning: unreachable code after
return statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Stmt_after_return)

## Root Cause

Unreachable code is the code whose statements cannot be executed under any circumstances. Jump statements, like `return`,
`break`, `continue`, and `throw`,  alter the normal flow of control within a program, making it possible to skip
certain parts of the code, terminate loops prematurely, or exit from functions. So any statements that come after a jump are effectively
unreachable.

Unreachable statements can be a sign of a logical error or oversight in the program’s design, leading to unexpected behavior at runtime.

```

function func(a) {
  let i = 10;
  return i + a;
  i++; // Noncompliant: this is never executed
}

```

Identify and remove unreachable statements from your code.

```

function func(a) {
  let i = 10;
  return i + a;
}

```
