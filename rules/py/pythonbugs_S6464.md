# Non-existent dictionary keys should not be accessed

**Key:** `pythonbugs:S6464`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonbugs

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

## Introduction

This rule raises an issue when trying to access a dictionary key that does not exist.

## Resources

### Documentation

  -  Python Documentation - [dict - setdefault](https://docs.python.org/3/library/stdtypes.html?highlight=setdefault#dict.setdefault)
  

  -  Python Documentation - [defaultdict](https://docs.python.org/3/library/collections.html#collections.defaultdict) 

  -  Python Documentation - [defaultdict -
  default_factory](https://docs.python.org/3/library/collections.html?highlight=default_factory#collections.defaultdict.default_factory)

## Root Cause

Trying to access a dictionary key that does not exist will raise a `KeyError` exception.

When trying to access or remove a key that may not be there, several solutions are possible:

  -  Use the `get()` method instead of a subscription. It will return `None` for a missing key instead of raising a
  `KeyError`. 

  -  Use the `setdefault()` method to provide keys that may be missing with a default value. 

  -  Check that the key is present in the dictionary with the `if key in dict:` construct. 

  -  Use a `try/except` block and handle the potential `KeyError` exception. 

  -  Use a `defaultdict` instead of a regular `dict` object, and provide a `default_factory` attribute. 

#### Noncompliant code example

```

def foo():
    my_dict = {'k1': 42}
    ...
    value = my_dict['k2']  # Noncompliant: the key "k2" does not exist.

```

#### Compliant solution

```

def foo():
    my_dict = {'k1': 42}
    ...
    if 'k2' in my_dict:
        value = my_dict['k2']

```
