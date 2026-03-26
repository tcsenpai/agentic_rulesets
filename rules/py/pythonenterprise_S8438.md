# Django view functions should declare URL parameters explicitly

**Key:** `pythonenterprise:S8438`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonenterprise

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `django`

## How To Fix (Django)

Replace the `**kwargs` parameter with explicit named parameters that match your URL pattern. Add type annotations to make the expected
types clear.

#### Noncompliant code example

```

def article_detail(request, **kwargs):
    article_id = kwargs['article_id']  # Noncompliant
    article = Article.objects.get(id=article_id)
    return render(request, 'article.html', {'article': article})

```

#### Compliant solution

```

def article_detail(request, article_id: int):
    article = Article.objects.get(id=article_id)
    return render(request, 'article.html', {'article': article})

```

When your view accepts multiple URL parameters, declare each one explicitly. This makes the view’s requirements immediately visible.

#### Noncompliant code example

```

def blog_post(request, **kwargs):
    year = kwargs['year']  # Noncompliant
    month = kwargs['month']  # Noncompliant
    slug = kwargs['slug']  # Noncompliant
    post = Post.objects.get(pub_date__year=year, pub_date__month=month, slug=slug)
    return render(request, 'post.html', {'post': post})

```

#### Compliant solution

```

def blog_post(request, year: int, month: int, slug: str):
    post = Post.objects.get(pub_date__year=year, pub_date__month=month, slug=slug)
    return render(request, 'post.html', {'post': post})

```

## Resources

### Documentation

  - Django Documentation - [Writing views](https://docs.djangoproject.com/en/stable/topics/http/views/)

  - Python Documentation - PEP 484 - [Type Hints](https://www.python.org/dev/peps/pep-0484/)

### Articles & blog posts

  - Django Views - [The Right Way: URL parameters in
  views](https://spookylukey.github.io/django-views-the-right-way/url-parameters.html)

## Introduction

This rule raises an issue when a Django view function uses `**kwargs` to accept URL parameters and then extracts them from the kwargs
dictionary, instead of declaring them explicitly in the function signature.

## Root Cause

When Django routes a URL to a view function, it passes captured URL parameters as keyword arguments. While Python’s `**kwargs` syntax
allows you to accept any keyword arguments, using it in view functions obscures what parameters the view actually expects.

Explicit parameter declarations make your code more transparent. When you look at a function signature like `def article_detail(request,
article_id: int)`, you immediately understand what data the view needs. Compare this to `def article_detail(request, **kwargs)` where
you must read the function body to discover that it expects an `article_id`.

This pattern also prevents you from using type annotations effectively. Type checkers like mypy cannot verify that you’re accessing the correct
keys from `kwargs`, or that the values have the expected types. With explicit parameters, type checkers can catch errors before
runtime.

Additionally, modern IDEs rely on function signatures to provide features like autocomplete, parameter hints, and refactoring support. When
parameters are hidden in `**kwargs`, these tools cannot help you as effectively.

The `**kwargs` pattern creates unnecessary indirection. Instead of Django passing `article_id` directly to your parameter, it
goes into a dictionary that you then unpack. This extra step adds no value and makes the code harder to follow.

### What is the potential impact?

Using `**kwargs` instead of explicit parameters reduces code clarity and maintainability. Developers must read the function body to
understand what URL parameters are required, making the code harder to understand and modify.

Type checking tools cannot verify parameter usage, potentially allowing type-related bugs to reach production. IDEs cannot provide accurate
autocomplete or refactoring support, slowing down development.

When URL patterns change, finding all affected views becomes more difficult because the parameters aren’t visible in function signatures. This
increases the risk of introducing bugs during refactoring.
