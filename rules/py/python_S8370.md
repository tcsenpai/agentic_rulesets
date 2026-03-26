# Query parameters should not be used in Flask POST requests

**Key:** `python:S8370`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: HIGH

**Tags:** `flask`

## How To Fix

Use path parameters for resource identification and request body for data. Replace query parameters with proper RESTful URL design.

#### Noncompliant code example

```

@app.route('/resource', methods=['POST'])
def update_text():
    key = request.args.get('key')  # Noncompliant
    data = request.get_data()
    # Process using key from query parameter
    return 'Updated'

```

#### Compliant solution

```

@app.route('/users/<user_id>', methods=['POST'])
def update_user(user_id):
    data = request.get_json()  # Get data from request body
    # Process user_id from path parameter
    return 'Updated'

```

## Introduction

This rule raises an issue when a Flask route handles POST requests and accesses query parameters using `request.args`.

## Root Cause

Using query parameters in POST requests violates REST principles and creates poorly designed APIs.

In RESTful design, POST requests should use:

  -  Path parameters to identify resources (e.g., `/users/123`) 

  -  Request body to send data payload 

Query parameters in POST requests have several problems:

  -  They expose internal implementation details in the URL 

  -  They make APIs less intuitive and harder to understand 

  -  They can reveal sensitive information in server logs, browser history, and referrer headers 

  -  They violate the principle that POST data should be in the request body 

For example, using `POST /resource?key=listOfUsers/user1` exposes the internal XPath structure. This tight coupling between the URL and
internal data structure makes the API fragile and harder to maintain.

Proper RESTful design keeps resource identification in the path and data in the body, creating cleaner, more maintainable APIs.

### What is the potential impact?

This design flaw can lead to:

  -  Poor API usability and developer experience 

  -  Exposure of internal implementation details 

  -  Security risks from sensitive data in URLs 

  -  Maintenance difficulties due to tight coupling 

  -  Violation of REST principles affecting API consistency

## Resources

### Documentation

  -  Flask URL Route Registrations - [Official Flask documentation
  on URL routing and path parameters](https://flask.palletsprojects.com/en/2.3.x/api/#url-route-registrations) 

  -  RESTful API Design Best Practices - [Comprehensive guide to RESTful API
  design principles](https://restfulapi.net/rest-api-design-tutorial-with-example/) 

  -  Flask Request Object - [Documentation for Flask’s request object and
  data access methods](https://flask.palletsprojects.com/en/2.3.x/api/#flask.Request)
