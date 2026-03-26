# Time-dependent expressions should not be used in class attributes

**Key:** `pythonenterprise:S8434`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonenterprise

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH
- **SECURITY**: HIGH

**Tags:** `django`, `pitfall`, `timing`

## Resources

### Documentation

  - Django Documentation - [Class-based views](https://docs.djangoproject.com/en/stable/topics/class-based-views/)

  - Python Documentation - [Classes](https://docs.python.org/3/tutorial/classes.html)

### Articles & blog posts

  - Django Views - The Right Way - [Static vs Dynamic](https://spookylukey.github.io/django-views-the-right-way/detail-view.html#discussion-static-vs-dynamic)

## How To Fix

Move the time-dependent logic from class attributes into methods that are called at request time. Django class-based views provide specific methods
like `get_queryset()` that are designed for this purpose.

#### Noncompliant code example

```

from datetime import date
from django.views.generic import ListView
from .models import Product

class ProductListView(ListView):
    # Evaluated once at import time
    queryset = Product.objects.filter(visible_until__gte=date.today())  # Noncompliant

```

#### Compliant solution

```

from datetime import date
from django.views.generic import ListView
from .models import Product

class ProductListView(ListView):
    def get_queryset(self):
        # Evaluated at each request
        return Product.objects.filter(visible_until__gte=date.today())

```

For timezone-aware applications, use Django’s timezone utilities and ensure the logic is in a method.

#### Noncompliant code example

```

from django.utils import timezone
from django.views.generic import ListView
from .models import Event

class UpcomingEventsView(ListView):
    # Evaluated once at import time
    queryset = Event.objects.filter(start_time__gte=timezone.now())  # Noncompliant

```

#### Compliant solution

```

from django.utils import timezone
from django.views.generic import ListView
from .models import Event

class UpcomingEventsView(ListView):
    def get_queryset(self):
        # Evaluated at each request
        return Event.objects.filter(start_time__gte=timezone.now())

```

## Introduction

This is an issue when time-dependent function calls (such as `date.today()`, `datetime.now()`, or
`timezone.now()`) are used in class-level attribute definitions, particularly in Django class-based views. The expression will be evaluated
once at module import time rather than at each request or method call.

## Root Cause

In Python, class-level attributes are evaluated when the class is defined, which happens at module import time. This occurs once when your
application starts up, not each time the class is instantiated or its methods are called.

When you use time-dependent expressions in class attributes, the value is computed once and then reused for the entire lifetime of the application.
This creates several problems:

  - The value becomes stale immediately after the first moment

  - In long-running applications (like web servers), the same outdated value is used for all subsequent requests

  - The code appears to work correctly during initial testing but fails in production

  - The bug is time-dependent and may not be noticed until the next day

This is particularly problematic in Django class-based views where developers might define querysets as class attributes:

```

class ProductListView(ListView):
    queryset = Product.objects.filter(visible_until__gte=date.today())

```

In this example, `date.today()` is called once when the module is imported. If the application starts on Monday, all requests on Tuesday
and beyond will still filter using Monday’s date, showing incorrect results.

The same issue applies to any time-dependent expression:

  - `datetime.now()` or `timezone.now()` for timestamp comparisons

  - `date.today()` for date-based filtering

  - Any expression that depends on the current time or date

This pattern violates the principle that query logic should be evaluated at request time, not at import time.

### What is the potential impact?

The application will use stale time-based data, leading to incorrect business logic:

  - Users may see products that should no longer be visible

  - Time-based access controls may fail to restrict access properly

  - Reports and analytics may show incorrect data

  - Scheduled content may appear at the wrong times

The bug is particularly insidious because it appears to work correctly when first deployed, only failing after time passes. This can lead to
delayed detection and difficult debugging sessions.
