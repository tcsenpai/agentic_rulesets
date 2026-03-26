# Querysets should use "select_related()" or "prefetch_related()" to avoid N+1 queries

**Key:** `pythonenterprise:S8440`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonenterprise

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `database`, `django`, `orm`, `performance`

## Introduction

This rule raises an issue when you iterate over a Django queryset and access related objects (foreign keys or many-to-many relationships) without
using `select_related()` or `prefetch_related()`. Each access triggers a separate database query, creating an N+1 query
problem.

## Resources

### Documentation

  - Django Documentation - [`select_related()`](https://docs.djangoproject.com/en/stable/ref/models/querysets/#select-related)

  - Django Documentation - [`prefetch_related()`](https://docs.djangoproject.com/en/stable/ref/models/querysets/#prefetch-related)

  - Django Documentation - [Database Access Optimization](https://docs.djangoproject.com/en/stable/topics/db/optimization/)

### Related rules

  - [S5380](/organizations/kynesyslabs/rules?open=python%3AS5380&rule_key=python%3AS5380) - SOQL queries should not be made inside loops

## Root Cause

When you fetch a list of objects from the database and then access their related objects in a loop, Django’s ORM executes a new database query for
each related object access. This is known as the "N+1 query problem" - one query to fetch N objects, plus N additional queries to fetch their related
data. This multiplies your database load and can significantly slow down your application. The problem becomes worse as your data grows. Each query
has overhead - network latency, connection management, query parsing - that adds up quickly.

Django provides two methods to solve this:

  - `select_related()` - Uses SQL JOINs to fetch related objects in a single query. Use this for `ForeignKey` and
  `OneToOneField` relationships ("to-one" relationships).

  - `prefetch_related()` - Executes a separate query for related objects but fetches them all at once. Use this for
  `ManyToManyField` and reverse `ForeignKey` relationships ("to-many" relationships).

Both methods load the related data upfront, so subsequent accesses use cached data instead of hitting the database again.

### What is the potential impact?

The performance impact of N+1 queries can be severe:

  - **Response time**: A page that should load in 100ms might take several seconds when making hundreds of unnecessary queries.

  - **Database load**: Your database server must handle far more queries than necessary, potentially affecting other parts of your
  application.

  - **Scalability**: As your data grows, the problem compounds. What works fine with 10 records becomes unusable with 1,000.

  - **Resource costs**: Higher database load may require more expensive infrastructure or cause throttling in cloud environments.

In production environments with real user traffic, N+1 queries are a common cause of performance bottlenecks and can make applications feel
sluggish or unresponsive.

## How To Fix

Use `select_related()` when accessing `ForeignKey` or `OneToOneField` relationships. This performs a SQL JOIN to
fetch related objects in a single query.

The following examples use these Django models:

```

from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100)

class Book(models.Model):
    authors = models.ManyToManyField(Author, related_name='books')

class Post(models.Model):
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

```

#### Noncompliant code example

```

# Accessing foreign key without optimization
posts = Post.objects.all()
for post in posts:
    print(post.author.name)  # Noncompliant: separate query for each author

```

#### Compliant solution

```

# Using select_related for foreign key
posts = Post.objects.select_related('author')
for post in posts:
    print(post.author.name)  # All authors fetched in one query with JOIN

```

Use `prefetch_related()` when accessing `ManyToManyField` or reverse `ForeignKey` relationships. This executes a
separate query but fetches all related objects at once.

#### Noncompliant code example

```

# Accessing many-to-many without optimization
authors = Author.objects.all()
for author in authors:
    print(author.books.all())  # Noncompliant: separate query for each author's books

```

#### Compliant solution

```

# Using prefetch_related for many-to-many
authors = Author.objects.prefetch_related('books')
for author in authors:
    print(author.books.all())  # All books fetched in one additional query

```
