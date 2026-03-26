# Applications should not create session cookies from untrusted input

**Key:** `pythonsecurity:S6287`
**Type:** VULNERABILITY
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonsecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: MEDIUM

**Tags:** `cwe`

## How To Fix (FastAPI)

The following code is vulnerable to Session Cookie Injection as it assigns a session cookie using untrusted data.

#### Noncompliant code example

```

from fastapi import APIRouter
from fastapi.responses import Response, RedirectResponse
from fastapi.requests import Request

router = APIRouter()

@router.get('/check-cookie')
async def check_cookie(request: Request, response: Response, cookie: str | None = None):
    if "session" not in request.cookies.keys():
        response.set_cookie("session", cookie)  # Noncompliant

```

#### Compliant solution

```

from fastapi import APIRouter
from fastapi.responses import Response, RedirectResponse
from fastapi.requests import Request

router = APIRouter()

@router.get('/check-cookie')
async def check_cookie(request: Request):
    if "session" not in request.cookies.keys():
        return RedirectResponse("/getcookie")

```

### How does this work?

Untrusted data, such as GET or POST request content, should always be considered tainted. Therefore, an application should not blindly assign the
value of a session cookie to untrusted data.

Session cookies should be generated using the built-in APIs of secure libraries that include session management instead of developing homemade
tools.
  

  Often, these existing solutions benefit from quality maintenance in terms of features, security, or hardening, and it is usually better to use these
  solutions than to develop your own.

## Root Cause

Session Cookie Injection occurs when a web application assigns session cookies to users using untrusted data.

Session cookies are used by web applications to identify users. Thus, controlling these enable control over the identity of the users within the
application.

The injection might occur via a GET parameter, and the payload, for example, `[https://example.com?cookie=injectedcookie](https://example.com?cookie=injectedcookie)`, delivered using phishing techniques.

### What is the potential impact?

A well-intentioned user opens a malicious link that injects a session cookie in their web browser. This forces the user into unknowingly browsing a
session that isn’t theirs.

Below are some real-world scenarios that illustrate some impacts of an attacker exploiting the vulnerability.

#### Sensitive data disclosure

A victim introduces sensitive data within the attacker’s application session that can later be retrieved by them. This can lead to a variety of
implications depending on what type of data is disclosed. Strictly confidential user data or organizational data leakage have different impacts.

#### Vulnerability chaining

An attacker not only manipulates a user into browsing an application using a session cookie of their control but also successfully detects and
exploits a self-XSS on the target application.
  

  The victim browses the vulnerable page using the attacker’s session and is affected by the XSS, which can then be used for a wide range of attacks
  including credential stealing using mirrored login pages.

## How To Fix (Django)

The following code is vulnerable to Session Cookie Injection as it assigns a session cookie using untrusted data.

#### Noncompliant code example

```

from django.shortcuts import render

def check_cookie(request):
    response = render(request, "welcome.html")

    if not "sessionid" in request.COOKIE:
        cookie = request.GET.get("cookie")
        response.set_cookie("sessionid", cookie)  # Noncompliant

    return response

```

#### Compliant solution

```

from django.http import HttpResponseRedirect
from django.shortcuts import render

def check_cookie(request):
    response = render(request, "welcome.html")

    if not "sessionid" in request.COOKIE:
        return HttpResponseRedirect("/getcookie")

    return response

```

### How does this work?

Untrusted data, such as GET or POST request content, should always be considered tainted. Therefore, an application should not blindly assign the
value of a session cookie to untrusted data.

Session cookies should be generated using the built-in APIs of secure libraries that include session management instead of developing homemade
tools.
  

  Often, these existing solutions benefit from quality maintenance in terms of features, security, or hardening, and it is usually better to use these
  solutions than to develop your own.

## Resources

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-384 - Session Fixation](https://cwe.mitre.org/data/definitions/384)

  - STIG Viewer - [Application Security and
  Development: V-222582](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222582) - The application must not re-use or recycle session IDs.

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.
