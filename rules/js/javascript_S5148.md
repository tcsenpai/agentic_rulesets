# Authorizing an opened window to access back to the originating window is security-sensitive

**Key:** `javascript:S5148`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Tags:** `cwe`, `phishing`

## How To Fix

## Recommended Secure Coding Practices

Use `noopener` to prevent untrusted pages from abusing `window.opener`.

## Sensitive Code Example

```

window.open("https://example.com/dangerous"); // Sensitive

```

## Compliant Solution

```

window.open("https://example.com/dangerous", "WindowName", "noopener");

```

## See

- 
OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

- 
[Reverse Tabnabbing](https://owasp.org/www-community/attacks/Reverse_Tabnabbing)

- 
CWE - [CWE-1022 - Use of Web Link to Untrusted Target with window.opener Access](https://cwe.mitre.org/data/definitions/1022)

- 
OWASP - [Top 10 2017 Category A6 - Security Misconfiguration](https://owasp.org/www-project-top-ten/2017/A6_2017-Security_Misconfiguration)

- 
[https://mathiasbynens.github.io/rel-noopener/](https://mathiasbynens.github.io/rel-noopener/)

## Assess The Problem

## Ask Yourself Whether

- 
The application opens untrusted external URL.

There is a risk if you answered yes to this question.

## Root Cause

A newly opened window having access back to the originating window could allow basic phishing attacks (the `window.opener` object is not
`null` and thus `window.opener.location` can be set to a malicious website by the opened page).

For instance, an attacker can put a link (say: "http://example.com/mylink") on a popular website that changes, when opened, the original page to
"http://example.com/fake_login". On "http://example.com/fake_login" there is a fake login page which could trick real users to enter their
credentials.
