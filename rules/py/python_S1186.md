# Functions and methods should not be empty

**Key:** `python:S1186`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `suspicious`

## Root Cause

An empty method is generally considered bad practice and can lead to confusion, readability, and maintenance issues. Empty methods bring no
functionality and are misleading to others as they might think the method implementation fulfills a specific and identified requirement.

There are several reasons for a method not to have a body:

  - It is an unintentional omission, and should be fixed to prevent an unexpected behavior in production.

  - It is not yet, or never will be, supported. In this case an exception should be thrown.

  - The method is an intentionally-blank override. In this case a nested comment should explain the reason for the blank override.

### Exceptions

No issue will be raised when the empty method is abstract and meant to be overridden in a subclass, i.e. it is decorated with
`abc.abstractmethod`, `abc.abstractstaticmethod`, `abc.abstractclassmethod` or `abc.abstractproperty`.
Note however that these methods should normally have a docstring explaining how subclasses should implement these methods.

```

import abc

class MyAbstractClass(abc.ABC):
    @abc.abstractproperty
    def myproperty(self):
        pass

    @abc.abstractclassmethod
    def myclassmethod(cls):
        pass

    @abc.abstractmethod
    def mymethod(self):
        pass

    @abc.abstractstaticmethod
    def mystaticmethod():
        pass

```

## How To Fix

#### Noncompliant code example

```

def shouldNotBeEmpty():  # Noncompliant - method is empty
    pass

def notImplemented():  # Noncompliant - method is empty
    pass

def emptyOnPurpose():  # Noncompliant - method is empty
    pass

```

#### Compliant solution

```

def shouldNotBeEmpty():
    doSomething()

def notImplemented():
    raise NotImplementedError("notImplemented() cannot be performed because ...")

def emptyOnPurpose():
    pass  # comment explaining why the method is empty

def emptyOnPurposeBis():
    """
    Docstring explaining why this function is empty.
    """

```
