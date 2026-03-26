# Delivering code in production with debug features activated is security-sensitive

**Key:** `python:S4507`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Tags:** `cwe`, `debug`, `error-handling`, `user-experience`

## Root Cause

Development tools and frameworks usually have options to make debugging easier for developers. Although these features are useful during
development, they should never be enabled for applications deployed in production. Debug instructions or error messages can leak detailed information
about the system, like the application’s path or file names.

## How To Fix

## Recommended Secure Coding Practices

Do not enable debugging features on production servers or applications distributed to end users.

## Sensitive Code Example

Django application startup:

```

from django.conf import settings

settings.configure(DEBUG=True)  # Sensitive when set to True
settings.configure(DEBUG_PROPAGATE_EXCEPTIONS=True)  # Sensitive when set to True

def custom_config(config):
    settings.configure(default_settings=config, DEBUG=True)  # Sensitive

```

Inside `settings.py` or `global_settings.py`, which are the default configuration files for a Django application:

```

DEBUG = True  # Sensitive
DEBUG_PROPAGATE_EXCEPTIONS = True  # Sensitive

```

Flask application startup:

```

from flask import Flask

app = Flask()
app.debug = True  # Sensitive
app.run(debug=True)  # Sensitive

```

The following code defines a GraphQL endpoint with GraphiQL enabled. While this might be a useful configuration during development, it should never
be enabled for applications deployed in production:

```

from flask import Flask
from graphql_server.flask import GraphQLView

app = Flask(__name__)

app.add_url_rule(
    '/graphql',
    view_func=GraphQLView.as_view(
        'graphql',
        schema=schema,
        graphiql=True # Sensitive
    )
)

```

## Compliant Solution

```

from django.conf import settings

settings.configure(DEBUG=False)
settings.configure(DEBUG_PROPAGATE_EXCEPTIONS=False)

def custom_config(config):
    settings.configure(default_settings=config, DEBUG=False)

```

```

DEBUG = False
DEBUG_PROPAGATE_EXCEPTIONS = False

```

```

from flask import Flask

app = Flask()
app.debug = False
app.run(debug=False)

```

```

from flask import Flask
from graphql_server.flask import GraphQLView

app = Flask(__name__)

app.add_url_rule(
    '/graphql',
    view_func=GraphQLView.as_view(
        'graphql',
        schema=schema
    )
)

```

## See

  - OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

  - OWASP - [Top 10 2017 Category A3 - Sensitive Data
  Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

  - CWE - [CWE-489 - Active Debug Code](https://cwe.mitre.org/data/definitions/489)

  - CWE - [CWE-215 - Information Exposure Through Debug Information](https://cwe.mitre.org/data/definitions/215)

## Assess The Problem

## Ask Yourself Whether

  - The code or configuration enabling the application debug features is deployed on production servers or distributed to end users.

  - The application runs by default with debug features activated.

There is a risk if you answered yes to any of those questions.
