# Writing cookies is security-sensitive

**Key:** `typescript:S2255`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** DEPRECATED
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

## How To Fix

## Recommended Secure Coding Practices

Cookies should only be used to manage the user session. The best practice is to keep all user-related information server-side and link them to the
user session, never sending them to the client. In a very few corner cases, cookies can be used for non-sensitive information that need to live longer
than the user session.

Do not try to encode sensitive information in a non human-readable format before writing them in a cookie. The encoding can be reverted and the
original information will be exposed.

Using cookies only for session IDs doesn’t make them secure. Follow [OWASP best practices](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#cookies) when you configure your
cookies.

As a side note, every information read from a cookie should be [Sanitized](https://www.owasp.org/index.php/Input_Validation_Cheat_Sheet).

## Sensitive Code Example

```

// === Built-in NodeJS modules ===
const http = require('http');
const https = require('https');

http.createServer(function(req, res) {
  res.setHeader('Set-Cookie', ['type=ninja', 'lang=js']); // Sensitive
});
https.createServer(function(req, res) {
  res.setHeader('Set-Cookie', ['type=ninja', 'lang=js']); // Sensitive
});

```

```

// === ExpressJS ===
const express = require('express');
const app = express();
app.use(function(req, res, next) {
  res.cookie('name', 'John'); // Sensitive
});

```

```

// === In browser ===
// Set cookie
document.cookie = "name=John"; // Sensitive

```

## See

- 
OWASP - [Top 10 2017 Category A3 - Sensitive Data Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

- 
CWE - [CWE-312 - Cleartext Storage of Sensitive Information](https://cwe.mitre.org/data/definitions/312)

- 
CWE - [CWE-315 - Cleartext Storage of Sensitive Information in a Cookie](https://cwe.mitre.org/data/definitions/315)

- 
Derived from FindSecBugs rule [COOKIE_USAGE](https://find-sec-bugs.github.io/bugs.htm#COOKIE_USAGE)

## Assess The Problem

## Ask Yourself Whether

- 
sensitive information is stored inside the cookie.

You are at risk if you answered yes to this question.

## Root Cause

This rule is deprecated, and will eventually be removed.

Using cookies is security-sensitive. It has led in the past to the following vulnerabilities:

- 
[CVE-2018-11639](https://www.cve.org/CVERecord?id=CVE-2018-11639)

- 
[CVE-2016-6537](https://www.cve.org/CVERecord?id=CVE-2016-6537)

Attackers can use widely-available tools to read cookies. Any sensitive information they may contain will be exposed.

This rule flags code that writes cookies.
