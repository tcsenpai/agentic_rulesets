# "locals()" should not be passed to a Django "render()" function

**Key:** `python:S6556`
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

## How To Fix

Instead of passing "locals()" to the "render()" function, explicitly define the context dictionary with only the variables that are required. This
way, sensitive data is not accidentally included in the context, and the code is easier to read and maintain.

#### Noncompliant code example

```

def my_view(request):
    username = "alice"
    password = "p@ssw0rd"
    context = locals()
    return render(request, "my_template.html", context)

```

#### Compliant solution

```

def my_view(request):
    username = "alice"
    context = {"username": username}
    return render(request, "my_template.html", context)

```

## Resources

### Documentation

[Django render() function](https://docs.djangoproject.com/en/4.1/topics/http/shortcuts/#render)

[Python locals() function](https://docs.python.org/3/library/functions.html#locals)

## Root Cause

Using the "locals()" function to pass context to a Django "render()" function can lead to security vulnerabilities and unexpected behavior.
"locals()" returns a dictionary of the current local scope, including any sensitive information that may be present in the function’s local namespace.
This means that if "locals()" is used to pass context to "render()", sensitive data such as passwords, keys, and other secrets could be leaked.

Additionally, using "locals()" to pass context can make code more difficult to read and understand. It can also make it harder to maintain code
over time.

## Introduction

This rule suggests avoiding the use of the built-in Python function "locals()" when passing context to a Django "render()" function.
