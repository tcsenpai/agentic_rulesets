# Tests should not be skipped without providing a reason

**Key:** `javascript:S1607`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** TEST
**Repository:** javascript

**Clean Code Attribute:** TESTED (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `bad-practice`, `confusing`, `tests`

## Root Cause

Disabling unit tests lead to a lack of visibility into why tests are ignored, a decline in code quality as underlying problems remain unaddressed,
and an increased maintenance burden due to the accumulation of disabled tests. It can also create a false sense of security about the stability of the
codebase and pose challenges for new developers who may lack the context to understand why tests were disabled. Proper documentation and clear reasons
for disabling tests are essential to ensure they are revisited and re-enabled once the issues are resolved.

This rule raises an issue when a test construct from Jasmine, Jest, Mocha, or Node.js Test Runner is disabled without providing an explanation. It
relies on the presence of a package.json file and looks at the dependencies to determine which testing framework is used.

## How To Fix (Jest)

A comment should be added before, on, or after the line of the unit test explaining why the test was disabled. Alternatively, if the test is no
longer relevant, it should be removed entirely.

#### Noncompliant code example

```

describe('foo', function() {
  test.skip('should do something', function(done) { // Noncompliant
    done();
  });
});

```

#### Compliant solution

```

describe('foo', function() {
  // Reason: There is a bug in the code
  test.skip('should do something', function(done) { // Compliant
    done();
  });
});

```

## How To Fix (Jasmine)

A comment should be added before, on, or after the line of the unit test explaining why the test was disabled. Alternatively, if the test is no
longer relevant, it should be removed entirely.

#### Noncompliant code example

```

describe('foo', function() {
  xit('should do something', function(done) { // Noncompliant
    done();
  });
});

```

#### Compliant solution

```

describe('foo', function() {
  // Reason: There is a bug in the code
  xit('should do something', function(done) { // Compliant
    done();
  });
});

```

## How To Fix (Mocha)

A comment should be added before, on, or after the line of the unit test explaining why the test was disabled. Alternatively, if the test is no
longer relevant, it should be removed entirely.

#### Noncompliant code example

```

describe('foo', function() {
  it.skip('should do something', function(done) { // Noncompliant
    done();
  });
});

```

#### Compliant solution

```

describe('foo', function() {
  // Reason: There is a bug in the code
  it.skip('should do something', function(done) { // Compliant
    done();
  });
});

```

## Resources

### Documentation

- 
Jasmine Documentation - [xit](https://jasmine.github.io/api/3.0/global.html#xit)

- 
Jest Documentation - [test.skip](https://jestjs.io/docs/api#testskipname-fn)

- 
Mocha Documentation - [Inclusive tests](https://mochajs.org/#inclusive-tests)

- 
Node.js Documentation - [Skipping tests](https://nodejs.org/docs/latest/api/test.html#skipping-tests)

## How To Fix (Node.js)

A non-empty string literal should be passed to the skip options or as an argument to the call to skip (`{ skip: 'reason' }`) on the test
context (`t.skip('reason')`), explaining why the test was disabled.

#### Noncompliant code example

```

const test = require('node:test');

test('should do something', { skip: true }, function(t) { // Noncompliant
  t.assert.ok(true);
});

test('should do something', function(t) {
  t.skip(); // Noncompliant
});

```

#### Compliant solution

```

const test = require('node:test');

test('should do something', { skip: 'There is a bug in the code' }, function(t) { // Compliant
  t.assert.ok(true);
});

test('should do something', function(t) {
  t.skip('There is a bug in the code'); // Compliant
});

```
