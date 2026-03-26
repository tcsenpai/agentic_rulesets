# Django models should define a "__str__" method

**Key:** `python:S6554`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `django`

## Root Cause

The `__str__` method in Django models is used to represent the model instance as a string. For example, the return value of this method
will be inserted in a template when displaying an object in the Django admin site. Without this method, the model instance will be represented by its
object identifier, which is not meaningful to end-users. This can result in confusion and make debugging more difficult.

## How To Fix

To fix this issue, the Django model must define a `__str__` method that returns a string representation of the instance. This string
should be meaningful to end-users and provide information about the model instance.

#### Noncompliant code example

```

from django.db import models

class MyModel(models.Model):
    name = models.CharField(max_length=100)

```

#### Compliant solution

```

from django.db import models

class MyModel(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

```

## Introduction

This rule ensures that Django models have a `__str__` method defined.

## Resources

### Documentation

[Django
Model.*str*()](https://docs.djangoproject.com/en/4.1/ref/models/instances/#django.db.models.Model.<em>str</em>)
