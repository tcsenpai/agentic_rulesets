# Fields of a Django ModelForm should be defined explicitly

**Key:** `python:S6559`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `django`

## Root Cause

In Django, when creating a `ModelForm`, it is common to use `exclude` to remove fields from the form. It is also possible to
set the `fields` value to `__all__` to conveniently indicate that all the model fields should be included in the form. However,
this can lead to security issues when new fields are added to the model, as they will automatically be included in the form, which may not be
intended. Additionally, `exclude` or `__all__` can make it harder to maintain the codebase by hiding the dependencies between
the model and the form.

## Introduction

This rule discourages the use of `exclude` or `__all__` with ModelForm in Django and suggests using fields instead.

## How To Fix

Developers should use the "fields" attribute instead of "exclude" or "all" when creating ModelForms in Django. This ensures that all fields are
explicitly listed and makes it clear what fields are included in the form.

#### Noncompliant code example

```

from django import forms

class MyForm(forms.ModelForm):
    class Meta:
        model = MyModel
        exclude = ['field1', 'field2']  # Noncompliant

class MyOtherForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = '__all__'  # Noncompliant

```

#### Compliant solution

```

from django import forms

class MyForm(forms.ModelForm):
    class Meta:
        model = MyModel
        fields = ['field3', 'field4']

```

## Resources

### Documentation

[Django ModelForm documentation](https://docs.djangoproject.com/en/4.1/topics/forms/modelforms/) [Django form fields documentation](https://docs.djangoproject.com/en/4.1/ref/forms/fields/)
