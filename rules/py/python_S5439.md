# HTML autoescape mechanism should not be globally disabled

**Key:** `python:S5439`
**Type:** VULNERABILITY
**Severity:** BLOCKER
**Status:** DEPRECATED
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **SECURITY**: BLOCKER

**Tags:** `deprecated`

## Root Cause

Template engines have an HTML autoescape mechanism that protects web applications against most common cross-site-scripting (XSS)
vulnerabilities.

By default, it automatically replaces HTML special characters in any template variables. This secure by design configuration should not be globally
disabled.

Escaping HTML from template variables prevents switching into any execution context, like `<script>`. Disabling autoescaping
forces developers to manually escape each template variable for the application to be safe. A more pragmatic approach is to escape by default and to
manually disable escaping when needed.

A successful exploitation of a cross-site-scripting vulnerability by an attacker allow him to execute malicious JavaScript code in a user’s web
browser. The most severe XSS attacks involve:

  - Forced redirection

  - Modify presentation of content

  - User accounts takeover after disclosure of sensitive information like session cookies or passwords

This rule supports the following libraries:

  - [Django Templates](https://github.com/django/django)

  - [Jinja2](https://github.com/pallets/jinja)

### Noncompliant code example

```

from jinja2 import Environment

env = Environment() # Noncompliant; New Jinja2 Environment has autoescape set to false
env = Environment(autoescape=False) # Noncompliant

```

### Compliant solution

```

from jinja2 import Environment
env = Environment(autoescape=True) # Compliant

```

## Resources

- [OWASP Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.md)
  - XSS Prevention Cheat Sheet

  - OWASP - [Top 10 2017 Category A7 - Cross-Site Scripting
  (XSS)](https://owasp.org/www-project-top-ten/2017/A7_2017-Cross-Site_Scripting_(XSS))

  - OWASP - [Top 10 2017 Category A6 - Security
  Misconfiguration](https://owasp.org/www-project-top-ten/2017/A6_2017-Security_Misconfiguration)

  - CWE - [CWE-79 - Improper Neutralization of Input During Web Page Generation ('Cross-site
  Scripting')](https://cwe.mitre.org/data/definitions/79)

  - CWE - [CWE-80 - Improper Neutralization of Script-Related HTML Tags in a Web Page (Basic
  XSS)](https://cwe.mitre.org/data/definitions/80)

  - CWE - [CWE-81 - Improper Neutralization of Script in an Error Message Web Page](https://cwe.mitre.org/data/definitions/81)

  - CWE - [CWE-82 - Improper Neutralization of Script in Attributes of IMG Tags in a Web
  Page](https://cwe.mitre.org/data/definitions/82)

  - CWE - [CWE-83 - Improper Neutralization of Script in Attributes in a Web Page](https://cwe.mitre.org/data/definitions/83)

  - CWE - [CWE-84 - Improper Neutralization of Encoded URI Schemes in a Web Page](https://cwe.mitre.org/data/definitions/84)

  - CWE - [CWE-85 - Doubled Character XSS Manipulations](https://cwe.mitre.org/data/definitions/85)

  - CWE - [CWE-86 - Improper Neutralization of Invalid Characters in Identifiers in Web
  Pages](https://cwe.mitre.org/data/definitions/86)

  - CWE - [CWE-87 - Improper Neutralization of Alternate XSS Syntax](https://cwe.mitre.org/data/definitions/87)

## Introduction

This rule is deprecated; use [S5247](/organizations/kynesyslabs/rules?open=python%3AS5247&rule_key=python%3AS5247) instead.
