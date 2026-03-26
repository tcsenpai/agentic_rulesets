# Sensitive data should not be passed in URL query parameters

**Key:** `pythonenterprise:S8435`
**Type:** VULNERABILITY
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonenterprise

**Clean Code Attribute:** TRUSTWORTHY (RESPONSIBLE)

## Impacts

- **SECURITY**: BLOCKER

**Tags:** `cwe`, `django`, `owasp`, `privacy`

## How To Fix (Django)

Move sensitive data from URL query parameters to the request body by changing from GET to POST requests. Use `request.POST` instead of
`request.GET` to retrieve the data.

#### Noncompliant code example

```

# URL: /api/reset-password?email=user@example.com&token=secret123
def reset_password(request):
    email = request.GET.get('email')  # Noncompliant
    token = request.GET.get('token')  # Noncompliant
    # Process password reset
    return HttpResponse('Password reset')

```

#### Compliant solution

```

# POST request with data in body
def reset_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        token = request.POST.get('token')
        # Process password reset
        return HttpResponse('Password reset')
    return HttpResponseBadRequest('Method not allowed')

```

## Root Cause

URL query parameters are visible in multiple locations throughout the request lifecycle, making them unsuitable for transmitting sensitive
data.

When a user makes a request, the complete URL including query parameters is recorded in:

  - Server access logs

  - Reverse proxy and load balancer logs

  - CDN (Content Delivery Network) logs

  - Browser history

  - Browser bookmarks (if the user saves the page)

  - Referrer headers when navigating to external sites

These logs are typically stored in plain text and may be:

  - Backed up to long-term storage

  - Accessible to system administrators and operations teams

  - Shared with third-party monitoring or analytics services

  - Inadvertently exposed through log aggregation systems

Unlike request bodies, which are not logged by default in most systems, URL parameters are considered part of the resource identifier and are
logged automatically. This creates multiple points where sensitive data can be leaked.

Additionally, URLs can be easily shared through:

  - Copy-paste operations

  - Screen sharing during meetings or support sessions

  - Screenshots or screen recordings

  - Email or chat messages

If a URL contains sensitive data, anyone with access to these logs or shared links can extract credentials, tokens, or personal information without
any additional authentication.

### What is the potential impact?

Exposing sensitive data in URLs can lead to serious security breaches:

  - **Credential theft**: Passwords or authentication tokens in URLs can be stolen from logs, allowing attackers to impersonate
  users

  - **Account takeover**: Password reset tokens or session identifiers in URLs enable unauthorized access to user accounts

  - **Data breaches**: Personal information like email addresses, phone numbers, or identification numbers can be harvested from
  logs

  - **API abuse**: Exposed API keys allow attackers to consume services, potentially incurring costs or accessing protected
  resources

  - **Compliance violations**: Logging personal data in URLs may violate regulations like GDPR, HIPAA, or PCI DSS, resulting in fines
  and legal consequences

  - **Persistent exposure**: Since logs are often retained for months or years, the exposure window extends far beyond the initial
  request

## Introduction

Sensitive information such as passwords, tokens, API keys, or personal data should not be passed in URL query parameters.

## Resources

### Documentation

  - Django Security Documentation - HTTPS - [Django’s official security
  guidelines including recommendations for handling sensitive data](https://docs.djangoproject.com/en/stable/topics/security/#ssl-https)

  - Django Request and Response Objects - [Documentation on accessing
  request data through GET, POST, and META attributes](https://docs.djangoproject.com/en/stable/ref/request-response/)

  - OWASP - Information Exposure Through Query Strings - [Detailed explanation of the risks of
  exposing sensitive data in URLs](https://owasp.org/www-community/vulnerabilities/Information_exposure_through_query_strings_in_url)

### Standards

  - CWE 598 - [Use of GET Request Method With Sensitive Query Strings](https://cwe.mitre.org/data/definitions/598.html)

  - OWASP Top 10 2021 A04 - [Insecure Design - includes improper handling of sensitive
  data](https://owasp.org/Top10/A04_2021-Insecure_Design/)
