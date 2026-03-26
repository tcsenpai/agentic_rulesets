# Logging should not be vulnerable to injection attacks

**Key:** `pythonsecurity:S5145`
**Type:** VULNERABILITY
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonsecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: LOW

**Tags:** `cwe`

## How To Fix (Flask)

The following code is vulnerable to log injection as it constructs log entries using untrusted data. An attacker can leverage this to manipulate
the chain of events being recorded.

#### Noncompliant code example

```

import logging

app = Flask(__name__)

@app.route('/example')
def log():
    data = request.args["data"]
    app.logger.critical("%s", data) # Noncompliant

```

#### Compliant solution

```

import logging
import base64

app = Flask(__name__)

@app.route('/example')
def log():
    data = request.args["data"]
    if data.isalnum():
        app.logger.critical("%s", data)
    else:
        app.logger.critical("Invalid Input: %s", base64.b64encode(data.encode('UTF-8')))

```

### How does this work?

Data used for logging should be content-restricted and typed. This can be done by validating the data content or sanitizing it.
  

  Validation and sanitization mainly revolve around preventing carriage return (CR) and line feed (LF) characters. However, further actions could be
  required based on the application context and the logged data usage.

Here, the example compliant code uses the `isalnum` function to ensure the untrusted data is safe. If not, it performs Base64 encoding
to protect from log injection.

## Root Cause

Log injection occurs when an application fails to sanitize untrusted data used for logging.

An attacker can forge log content to prevent an organization from being able to trace back malicious activities.

### What is the potential impact?

If an attacker can insert arbitrary data into a log file, the integrity of the chain of events being recorded can be compromised.
  

  This frequently occurs because attackers can inject the log entry separator of the logger framework, commonly newlines, and thus insert artificial
  log entries.
  

  Other attacks could also occur requiring only field pollution, such as cross-site scripting (XSS) or code injection (for example, Log4Shell) if the
  logged data is fed to other application components, which may interpret the injected data differently.
  

The focus of this rule is newline character replacement.

#### Log Forge

An attacker, able to create independent log entries by injecting log entry separators, inserts bogus data into a log file to conceal his malicious
activities. This obscures the content for an incident response team to trace the origin of the breach as the indicators of compromise (IoCs) lead to
fake application events.

## Resources

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2021 Category A9 - Security Logging and
  Monitoring Failures](https://owasp.org/Top10/A09_2021-Security_Logging_and_Monitoring_Failures/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - OWASP - [Top 10 2017 Category A10 -
  Insufficient Logging & Monitoring](https://owasp.org/www-project-top-ten/2017/A10_2017-Insufficient_Logging%2526Monitoring)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-117 - Improper Output Neutralization for Logs](https://cwe.mitre.org/data/definitions/117)

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.

## How To Fix (Python Standard Library)

The following code is vulnerable to log injection as it constructs log entries using untrusted data. An attacker can leverage this to manipulate
the chain of events being recorded.

#### Noncompliant code example

```

import logging

logger = logging.getLogger(__name__)

@app.route('/example')
def log():
    data = request.args["data"]
    logger.log(logging.CRITICAL, "%s", data) # Noncompliant

```

#### Compliant solution

```

import logging
import base64

logger = logging.getLogger(__name__)

@app.route('/example')
def log():
    data = request.args["data"]
    if data.isalnum():
        logger.log(logging.CRITICAL, "%s", data)
    else:
        logger.log(logging.CRITICAL, "Invalid Input: %s", base64.b64encode(data.encode('UTF-8')))

```

### How does this work?

Data used for logging should be content-restricted and typed. This can be done by validating the data content or sanitizing it.
  

  Validation and sanitization mainly revolve around preventing carriage return (CR) and line feed (LF) characters. However, further actions could be
  required based on the application context and the logged data usage.

Here, the example compliant code uses the `isalnum` function to ensure the untrusted data is safe. If not, it performs Base64 encoding
to protect from log injection.
