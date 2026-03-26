# Test files should contain at least one test case

**Key:** `typescript:S2187`
**Type:** CODE_SMELL
**Severity:** BLOCKER
**Status:** READY
**Language:** TypeScript
**Scope:** TEST
**Repository:** typescript

**Clean Code Attribute:** TESTED (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: BLOCKER

**Tags:** `confusing`, `jasmine`, `jest`, `mocha`, `node`, `tests`, `unused`

## How To Fix

Add test cases to the file or delete it if it isn’t needed anymore.

#### Noncompliant code example

```

// eval.test.js

/* no test cases */

```

#### Compliant solution

```

// eval.test.js

it('1 + 2 should give 3', () => {
    expect(1 + 2).toBe(3);
});

```

## Root Cause

Test files in JavaScript and TypeScript are meant to contain test cases. These test cases are used to verify the functionality of your code and
ensure that it behaves as expected. If a test file doesn’t contain any test cases, it’s not serving its purpose.

A test file without test cases might indicate:

- 
An incomplete test suite: Perhaps the developer started writing tests but didn’t finish.

- 
A mistake: The developer might have accidentally deleted the test cases or moved them to another file.

This rule flags any file that has `.test` or `.spec` as part of its suffix but does not contain any test cases defined using
the different forms of the `it` and `test` functions from Jasmine, Jest, Mocha, or Node.js testing API.

## Resources

### Documentation

- 
Jasmine docs - [API](https://jasmine.github.io/api/edge/global)

- 
Jest docs - [API](https://jestjs.io/docs/api)

- 
Mocha docs - [API](https://mochajs.org/#getting-started)

- 
Node.js docs - [API](https://nodejs.org/api/test.html)
