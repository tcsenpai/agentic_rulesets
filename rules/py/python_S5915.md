# Assertions should not be made at the end of blocks expecting an exception

**Key:** `python:S5915`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** TEST
**Repository:** python

**Clean Code Attribute:** TESTED (ADAPTABLE)

## Impacts

- **RELIABILITY**: HIGH

**Tags:** `pitfall`, `tests`, `unused`

## Root Cause

Using `pytest.raises` or `unittest.TestCase.assertRaises` will assert that an exception is raised in the following block.
Ending such block in an assertion means that the test can succeed with that last assertion never being executed.

### Noncompliant code example

```

import pytest
def foo(): return 1 / 0
def bar(): return 42
def test_something():
  with pytest.raises(ZeroDivisionError):
    foo()
    assert bar() == 42  # Noncompliant

```

### Compliant solution

```

import pytest
def foo(): return 1 / 0
def bar(): return 42
def test_something():
  with pytest.raises(ZeroDivisionError):
    foo()
  assert bar() == 42

```

## Resources

- [Unittest: assertRaises](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertRaises)

  - [Pytest: assertions about expected
  exceptions](https://docs.pytest.org/en/stable/assert.html#assertions-about-expected-exceptions)
