# Tests should be stable

**Key:** `typescript:S5973`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** TEST
**Repository:** typescript

**Clean Code Attribute:** TESTED (ADAPTABLE)

## Impacts

- **RELIABILITY**: MEDIUM
- **MAINTAINABILITY**: MEDIUM

**Tags:** `design`, `tests`, `unpredictable`

## Resources

### Documentation

- 
Jest docs - [jest.retryTimes()](https://jestjs.io/docs/jest-object#jestretrytimesnumretries-options)

- 
Mocha docs - [Retry tests](https://mochajs.org/#retry-tests)

### Articles & blog posts

- 
Spotify Engineering - [Test
Flakiness - Methods for identifying and dealing with flaky tests](https://engineering.atspotify.com/2019/11/18/test-flakiness-methods-for-identifying-and-dealing-with-flaky-tests/)

## Root Cause

Unstable / flaky tests are tests which sometimes pass and sometimes fail, without any code change. Obviously, they slow down developments when
developers have to rerun failed tests. However, the real problem is that you can’t completely trust these tests, they might fail for many
different reasons and you don’t know if any of them will happen in production.

Some tools, such as Jest, enable developers to automatically retry flaky tests. This might be acceptable as a temporary solution, but it should
eventually be fixed. The more flaky tests you add, the more chances there are for a bug to arrive in production.

This rule raises an issue when these functions are called with a value higher than `0`:
* `jest.retry()`
* `this.retries()` inside a Mocha test case

## How To Fix

Make your test stable so that it passes on the first try, or remove it.

#### Noncompliant code example

```

jest.retryTimes(3); // Noncompliant

describe('API.foo()', function() {
  it('should return 5 when computing ...', function() {
    doSomethingUnstable();
  });
});

```
