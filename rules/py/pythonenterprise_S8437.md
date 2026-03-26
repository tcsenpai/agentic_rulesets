# Class-Based Views should override "get_context_data" correctly

**Key:** `pythonenterprise:S8437`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonenterprise

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH
- **MAINTAINABILITY**: MEDIUM

**Tags:** `django`, `framework`

## Resources

### Documentation

  - Django Documentation - [TemplateView](https://docs.djangoproject.com/en/stable/ref/class-based-views/base/#django.views.generic.base.TemplateView)

### Articles & blog posts

  - Django Views - The Right Way - [Context data](https://spookylukey.github.io/django-views-the-right-way/context-data.html)

## Root Cause

Django Class-Based Views use the `get_context_data` method to build the context dictionary that gets passed to templates. When you
override this method, you need to follow Django’s conventions to ensure your view works correctly.

The method signature must include `**kwargs` as a parameter. This allows the method to accept keyword arguments that may be passed from
URL patterns or parent view classes. Without this parameter, your view will raise a `TypeError` at runtime when Django tries to pass these
arguments.

For example, if your URL pattern captures a parameter like `<int:pk>`, Django will pass this as a keyword argument to
`get_context_data`. A method signature without `**kwargs` cannot accept this argument, causing the view to fail.

Additionally, you must call `super().get_context_data(**kwargs)` to ensure that context data from parent classes is properly included.
Django’s view hierarchy relies on this chain of calls to build the complete context. Parent classes may add important context variables (like
`view`, `object`, or pagination data) that your template or other parts of your application expect to be present.

Skipping the `super()` call means you start with an empty context dictionary instead of building on top of the parent’s context.

### What is the potential impact?

Without the correct method signature, the application will crash at runtime with a `TypeError` when the view receives URL parameters or
when parent classes try to pass keyword arguments. This results in a broken user experience and potential service disruption.

Without calling `super()`, the application may appear to work initially but will have missing context data. This can cause:

  - Template rendering errors when variables are unexpectedly missing

  - Silent failures where features don’t work as expected

  - Difficult-to-debug issues that only appear in specific scenarios

These issues may not be caught during initial development and testing, only appearing later when you add URL parameters, use certain mixins, or
rely on features provided by parent view classes.

## Introduction

This rule raises an issue when a Django Class-Based View overrides the `get_context_data` method without the correct signature
(`**kwargs` parameter) or without calling `super().get_context_data(**kwargs)`.

## How To Fix

Add the `**kwargs` parameter to the method signature and call `super().get_context_data(**kwargs)` to get the parent context.
Then add your custom context data to this dictionary before returning it.

#### Noncompliant code example

```

class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self):  # Noncompliant: "**kwargs" parameter and call to "super" are missing
        context = {}
        context['today'] = date.today()
        return context

```

#### Compliant solution

```

class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['today'] = date.today()
        return context

```

Even if you include the `**kwargs` parameter, you must still call `super().get_context_data(**kwargs)` to ensure parent
context is included.

#### Noncompliant code example

```

class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = {}  # Noncompliant: not calling super()
        context['today'] = date.today()
        return context

```

#### Compliant solution

```

class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['today'] = date.today()
        return context

```

When calling `super().get_context_data()`, you must pass the `**kwargs` to ensure all arguments are properly forwarded
through the view hierarchy.

#### Noncompliant code example

```

class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self):  # Noncompliant: missing **kwargs
        context = super().get_context_data()  # Noncompliant: not passing **kwargs
        context['today'] = date.today()
        return context

```

#### Compliant solution

```

class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['today'] = date.today()
        return context

```
