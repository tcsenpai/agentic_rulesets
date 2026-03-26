# Stack traces should not be disclosed

**Key:** `pythonsecurity:S6776`
**Type:** VULNERABILITY
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonsecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: LOW

## How To Fix (Flask)

Implement proper error handling by reporting customized error messages that do not contain a detailed stack trace. Log the exception stack trace if
needed.

#### Noncompliant code example

```

@app.errorhandler(500)
def internal_server_error(error):
    error_message = traceback.format_stack()
    return render_template('error.html', error_message=error_message), 500

```

#### Compliant solution

```

@app.errorhandler(500)
def internal_server_error(error):
    error_message = "Internal Server Error"
    logging.exception()
    return render_template('error.html', error_message=error_message), 500

```

## Resources

### Documentation

  - Python Documentation - [traceback — Print or retrieve a stack traceback](https://docs.python.org/3/library/traceback.html)

### Standards

  - OWASP - [Top 10 2021 Category A4 - Insecure Design](https://owasp.org/Top10/A04_2021-Insecure_Design/)

  - OWASP - [Top 10 2017 Category A3 - Sensitive Data
  Exposure](https://www.owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

  - CWE - [CWE-209 - Generation of Error Message Containing Sensitive Information](https://cwe.mitre.org/data/definitions/209)

  - CWE - [CWE-489 - Active Debug Code](https://cwe.mitre.org/data/definitions/489)

  - STIG Viewer - [Application Security and
  Development: V-222610](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222610) - The application must generate error messages that provide information necessary for corrective actions without revealing
  information that could be exploited by adversaries.

## Root Cause

Exposing stack traces and technically verbose error messages weakens the application in many aspects:

  - Traces of filenames, and folder hierarchies can expose architecture and implementation details, which attackers can deduce vulnerabilities
  of.

  - Errors can be used as "side-channel" information to facilitate vulnerability exploitation.

  - Depending on the web app stack, injection of data within errors can actually lead to vulnerabilities, such as XSS.
