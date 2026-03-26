# Allowing both safe and unsafe HTTP methods is security-sensitive

**Key:** `python:S3752`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Tags:** `cwe`, `django`, `flask`

## How To Fix

## Recommended Secure Coding Practices

For all the routes/controllers of an application, the authorized HTTP methods should be explicitly defined and safe HTTP methods should only be
used to perform read-only operations.

## Sensitive Code Example

For [Django](https://www.djangoproject.com/):

```

# No method restriction
def view(request):  # Sensitive
    return HttpResponse("...")

```

```

@require_http_methods(["GET", "POST"])  # Sensitive
def view(request):
    return HttpResponse("...")

```

For [Flask](https://flask.palletsprojects.com/en/1.1.x/):

```

@methods.route('/sensitive', methods=['GET', 'POST'])  # Sensitive
def view():
    return Response("...", 200)

```

## Compliant Solution

For [Django](https://www.djangoproject.com/):

```

@require_http_methods(["POST"])
def view(request):
    return HttpResponse("...")

```

```

@require_POST
def view(request):
    return HttpResponse("...")

```

```

@require_GET
def view(request):
    return HttpResponse("...")

```

```

@require_safe
def view(request):
    return HttpResponse("...")

```

For [Flask](https://flask.palletsprojects.com/en/1.1.x/):

```

@methods.route('/compliant1')
def view():
    return Response("...", 200)

```

```

@methods.route('/compliant2', methods=['GET'])
def view():
    return Response("...", 200)

```

## See

  - OWASP - [Top 10 2021 Category A1 - Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/)

  - OWASP - [Top 10 2021 Category A4 - Insecure Design](https://owasp.org/Top10/A04_2021-Insecure_Design/)

  - OWASP - [Top 10 2017 Category A5 - Broken Access
  Control](https://owasp.org/www-project-top-ten/2017/A5_2017-Broken_Access_Control)

  - CWE - [CWE-352 - Cross-Site Request Forgery (CSRF)](https://cwe.mitre.org/data/definitions/352)

  - [OWASP: Cross-Site Request Forgery](https://owasp.org/www-community/attacks/csrf)

  - [Django](https://docs.djangoproject.com/en/3.1/topics/http/decorators/#allowed-http-methods) - Allowed HTTP Methods

  - [Flask](https://flask.palletsprojects.com/en/1.1.x/quickstart/#http-methods) - HTTP Methods

## Assess The Problem

## Ask Yourself Whether

  - HTTP methods are not defined at all for a route/controller of the application.

  - Safe HTTP methods are defined and used for a route/controller that can change the state of an application.

There is a risk if you answered yes to any of those questions.

## Root Cause

An HTTP method is safe when used to perform a read-only operation, such as retrieving information. In contrast, an unsafe HTTP method is used to
change the state of an application, for instance to update a user’s profile on a web application.

Common safe HTTP methods are GET, HEAD, or OPTIONS.

Common unsafe HTTP methods are POST, PUT and DELETE.

Allowing both safe and unsafe HTTP methods to perform a specific operation on a web application could impact its security, for example CSRF
protections are most of the time only protecting operations performed by unsafe HTTP methods.
