# REST API actions should be annotated with an HTTP verb attribute

**Key:** `python:S6965`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `flask`

## Introduction

This is an issue when a Flask route decorator does not specify the methods parameter, especially if the route handler checks request.method for
methods other than GET.

## Root Cause

Flask routes only accept GET requests by default when no methods parameter is specified. This can cause unexpected "Method Not Allowed" errors at
runtime.

When developers write route handlers that check request.method for POST, PUT, DELETE, or other HTTP methods, they often forget to explicitly allow
these methods in the route decorator. This creates a mismatch between what the code expects and what Flask actually allows.

For example, if a route handler checks for POST requests but the decorator doesn’t include POST in the methods list, any POST request to that
endpoint will result in a 405 Method Not Allowed error before the handler code even runs.

Explicitly specifying allowed methods makes the code more readable and prevents these runtime errors. It also serves as documentation, clearly
showing which HTTP methods the endpoint supports.

### What is the potential impact?

This issue can cause runtime errors that prevent users from successfully submitting forms or making API calls. The "Method Not Allowed" errors can
be confusing to debug, especially for developers who are new to Flask. In production, this can lead to broken functionality and poor user
experience.

## Resources

### Documentation

Flask Routing Documentation - [https://flask.palletsprojects.com/en/2.3.x/quickstart/#routing%5BOfficial](https://flask.palletsprojects.com/en/2.3.x/quickstart/#routing%5BOfficial)
Flask documentation on URL routing and HTTP methods]

Flask HTTP Methods - [https://flask.palletsprojects.com/en/2.3.x/quickstart/#http-methods%5BFlask](https://flask.palletsprojects.com/en/2.3.x/quickstart/#http-methods%5BFlask)
documentation specifically about handling different HTTP methods]

## How To Fix (Flask)

Add the methods parameter to the route decorator and specify all HTTP methods that the route should accept. Include all methods that are checked
within the handler function.

#### Noncompliant code example

```

@app.route('/api/users')  # Noncompliant
def handle_users():
    if request.method == 'POST':
        return create_user()
    return get_users()

```

#### Compliant solution

```

@app.route('/api/users', methods=['GET', 'POST'])
def handle_users():
    if request.method == 'POST':
        return create_user()
    return get_users()

```

For routes that only handle GET requests, explicitly specify methods=['GET'] to make the intent clear, even though GET is the default.

#### Noncompliant code example

```

@app.route('/dashboard')
def dashboard():  # Noncompliant
    return render_template('dashboard.html')

```

#### Compliant solution

```

@app.route('/dashboard', methods=['GET'])
def dashboard():
    return render_template('dashboard.html')

```
