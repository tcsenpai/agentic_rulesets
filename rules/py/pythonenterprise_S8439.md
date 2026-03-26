# Django view functions should include all URL parameters in their signature

**Key:** `pythonenterprise:S8439`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonenterprise

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: BLOCKER
- **RELIABILITY**: BLOCKER

**Tags:** `django`, `url-routing`

## How To Fix (Django)

Add all URL parameters to the view function signature. The parameter names must match those defined in the URL pattern (the part after the colon in
the path converter).

#### Noncompliant code example

```

# urls.py
path('products/<slug:slug>/', views.product_detail)

# views.py
def product_detail(request):  # Noncompliant
    return TemplateResponse(request, 'shop/product_detail.html', {})

```

#### Compliant solution

```

# urls.py
path('products/<slug:slug>/', views.product_detail)

# views.py
def product_detail(request, slug):
    return TemplateResponse(request, 'shop/product_detail.html', {'slug': slug})

```

For URL patterns with multiple parameters, include all of them in the function signature in any order (Django passes them as keyword
arguments).

#### Noncompliant code example

```

# urls.py
path('blog/<int:year>/<int:month>/<slug:slug>/', views.post_detail)

# views.py
def post_detail(request, year):  # Noncompliant
    return TemplateResponse(request, 'blog/post.html', {})

```

#### Compliant solution

```

# urls.py
path('blog/<int:year>/<int:month>/<slug:slug>/', views.post_detail)

# views.py
def post_detail(request, year, month, slug):
    return TemplateResponse(request, 'blog/post.html', {
        'year': year,
        'month': month,
        'slug': slug
    })

```

You can add type hints to make the parameter types explicit and improve code clarity. The type should match the path converter used in the URL
pattern.

#### Noncompliant code example

```

# urls.py
path('products/<int:pk>/', views.product_detail)

# views.py
def product_detail(request):  # Noncompliant
    return TemplateResponse(request, 'shop/product_detail.html', {})

```

#### Compliant solution

```

# urls.py
path('products/<int:pk>/', views.product_detail)

# views.py
def product_detail(request, pk: int):
    return TemplateResponse(request, 'shop/product_detail.html', {'pk': pk})

```

## Root Cause

Django’s URL routing system extracts parameters from URLs and passes them as arguments to view functions. When you define a URL pattern like
`path('products/<slug:slug>/', views.product_detail)`, Django expects the `product_detail` function to accept a parameter
named `slug`.

If the view function signature doesn’t include all the parameters defined in the URL pattern, Django will attempt to call the function with
arguments it doesn’t accept. This results in a `TypeError` at runtime when a user visits that URL.

For example, with this URL pattern:

```

path('products/<slug:slug>/', views.product_detail)

```

Django will try to call `product_detail(request, slug='some-product')`. If your function is defined as `def
product_detail(request):`, Python will raise a `TypeError` because the function doesn’t accept the `slug` argument.

This is different from class-based views, where parameters are automatically available in `self.kwargs`. With function-based views, you
must explicitly declare each URL parameter in the function signature.

The parameter names in your function must exactly match the parameter names in the URL pattern (the part after the colon in
`<slug:slug>`). The type converter (the part before the colon) determines what type of value Django will pass, but doesn’t affect the
parameter name.

### What is the potential impact?

When a user visits a URL that matches the pattern, the application will crash with a `TypeError`. This prevents the page from loading
and results in a 500 Internal Server Error response.

This affects:

  - **User experience**: Users cannot access the intended functionality

  - **Application reliability**: The error occurs on every request to that URL

  - **Debugging time**: The error only appears at runtime, not during development unless that specific URL is tested

### Exceptions

This rule does not raise and issue if the view function captures all the path parameters with the help of `**kwargs`.

## Introduction

This rule raises an issue when a Django view function is referenced in a URL pattern that captures parameters, but the function signature does not
include all of those parameters.

## Resources

### Documentation

  - Django Documentation - [URL dispatcher](https://docs.djangoproject.com/en/stable/topics/http/urls/)

### Articles & blog posts

  - Django Views - The Right Way - [URL parameters in
  views](https://spookylukey.github.io/django-views-the-right-way/url-parameters.html)
