# HTTP response headers should not be vulnerable to response splitting attacks

**Key:** `pythonsecurity:S6839`
**Type:** VULNERABILITY
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonsecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: BLOCKER

## Resources

### Documentation

  - OWASP - [HTTP Response Splitting](https://www.owasp.org/index.php/HTTP_Response_Splitting)

### Standards

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-113 - Improper Neutralization of CRLF Sequences in HTTP Headers ('HTTP Response
  Splitting')](https://cwe.mitre.org/data/definitions/113)

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.

## Introduction

HTTP Response Splitting is a type of web application vulnerability that occurs when an attacker manipulates the data input into HTTP headers. This
manipulation can lead to the creation of additional, unauthorized HTTP responses. The vulnerability arises when user-supplied data is not properly
validated and sanitized before being included in an HTTP response header. This can potentially allow an attacker to control the contents of the HTTP
response received by other users, leading to a variety of consequences such as cross-site scripting (XSS), session hijacking, cache poisonning, or
malware delivery.

## Root Cause

Without proper validation or sanitation, an attacker with control over a header’s content could insert line return characters in it and inject
arbitrary content in the HTTP response. This includes headers, their content, and the response body.

### What is the potential impact

HTTP Response Splitting is a significant security concern due to its potential to compromise the integrity and confidentiality of web applications
and their users' data. Typical exploitation scenarios include Cross-Site Scripting (XSS), phishing attacks or cache poisonning.

#### Cross-Site Scripting (XSS)

When an attacker successfully exploits an HTTP Response Splitting vulnerability, they can inject malicious scripts into the HTTP response. These
scripts can be executed in the user’s browser, leading to an XSS attack. This can result in unauthorized access to sensitive user data, such as login
credentials or personal information.

#### Phishing Attacks

An attacker can use this vulnerability to redirect users to a malicious website that looks identical to the original one. Unaware users might
provide sensitive information like usernames, passwords, or credit card details, thinking they are on a legitimate site.

#### Cache poisonning

By controlling the content and headers of the HTTP response, an attacker can force the application’s hosting infrastructure to store a maliciously
crafted web page in a cache. Every user that will later try to access the page or resource which cached version has been poisoned will therefore be
presented with malicious content.

Such an attack can make the impact of other mentioned exploitation scenario higher.

## How To Fix

As a best practice, applications that construct response headers using user-provided data should always implement rigorous validation or sanitation
of this data.

Also, note that most high-level and modern web development frameworks integrate a built-in protection measure and are thus immune to response
splitting attacks. Using such a framework should be considered.

#### Noncompliant code example

```

from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

class ReqHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        self.send_response(200)
        self.send_header("Content-Type", params.get('accept')[0]) # Noncompliant
        self.end_headers()
        self.wfile.write(bytes("Hello World!", "utf-8"))

```

#### Compliant solution

```

from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs, quote

class ReqHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        self.send_response(200)
        self.send_header("Content-Type", quote(params.get('accept')[0])) # Compliant
        self.end_headers()
        self.wfile.write(bytes("Hello World!", "utf-8"))

```

### How does this work?

By applying a URL encoding to an untrusted header value, the application ensures that all special characters are properly escaped before they are
added to the HTTP response. Especially `\r` (Carriage Return) and `\n` (Line Feed) characters will be encoded to
`%0D` and `%OA` and won’t be able to alter the HTTP response’s semantics.
