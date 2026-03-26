# Creating cookies without the "HttpOnly" flag is security-sensitive

**Key:** `typescript:S3330`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `cwe`, `express.js`, `privacy`

## How To Fix

## Recommended Secure Coding Practices

- 
By default the `HttpOnly` flag should be set to *true* for most of the cookies and it’s mandatory for session /
sensitive-security cookies.

## Sensitive Code Example

[cookie-session](https://www.npmjs.com/package/cookie-session) module:

```

let session = cookieSession({
  httpOnly: false,// Sensitive
});  // Sensitive

```

[express-session](https://www.npmjs.com/package/express-session) module:

```

const express = require('express'),
const session = require('express-session'),

let app = express()
app.use(session({
  cookie:
  {
    httpOnly: false // Sensitive
  }
})),

```

[cookies](https://www.npmjs.com/package/cookies) module:

```

let cookies = new Cookies(req, res, { keys: keys });

cookies.set('LastVisit', new Date().toISOString(), {
  httpOnly: false // Sensitive
}); // Sensitive

```

[csurf](https://www.npmjs.com/package/csurf) module:

```

const cookieParser = require('cookie-parser');
const csrf = require('csurf');
const express = require('express');

let csrfProtection = csrf({ cookie: { httpOnly: false }}); // Sensitive

```

## Compliant Solution

[cookie-session](https://www.npmjs.com/package/cookie-session) module:

```

let session = cookieSession({
  httpOnly: true,// Compliant
});  // Compliant

```

[express-session](https://www.npmjs.com/package/express-session) module:

```

const express = require('express');
const session = require('express-session');

let app = express();
app.use(session({
  cookie:
  {
    httpOnly: true // Compliant
  }
}));

```

[cookies](https://www.npmjs.com/package/cookies) module:

```

let cookies = new Cookies(req, res, { keys: keys });

cookies.set('LastVisit', new Date().toISOString(), {
  httpOnly: true // Compliant
}); // Compliant

```

[csurf](https://www.npmjs.com/package/csurf) module:

```

const cookieParser = require('cookie-parser');
const csrf = require('csurf');
const express = require('express');

let csrfProtection = csrf({ cookie: { httpOnly: true }}); // Compliant

```

## See

- 
OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

- 
[OWASP HttpOnly](https://owasp.org/www-community/HttpOnly)

- 
OWASP - [Top 10 2017 Category A7 - Cross-Site Scripting
(XSS)](https://owasp.org/www-project-top-ten/2017/A7_2017-Cross-Site_Scripting_(XSS))

- 
CWE - [CWE-1004 - Sensitive Cookie Without 'HttpOnly' Flag](https://cwe.mitre.org/data/definitions/1004)

- 
Derived from FindSecBugs rule [HTTPONLY_COOKIE](https://find-sec-bugs.github.io/bugs.htm#HTTPONLY_COOKIE)

- 
STIG Viewer - [Application Security and
Development: V-222575](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222575) - The application must set the HTTPOnly flag on session cookies.

## Root Cause

When a cookie is configured with the `HttpOnly` attribute set to *true*, the browser guaranties that no client-side script will
be able to read it. In most cases, when a cookie is created, the default value of `HttpOnly` is *false* and it’s up to the
developer to decide whether or not the content of the cookie can be read by the client-side script. As a majority of Cross-Site Scripting (XSS)
attacks target the theft of session-cookies, the `HttpOnly` attribute can help to reduce their impact as it won’t be possible to
exploit the XSS vulnerability to steal session-cookies.

## Assess The Problem

## Ask Yourself Whether

- 
the cookie is sensitive, used to authenticate the user, for instance a *session-cookie*

- 
the `HttpOnly` attribute offer an additional protection (not the case for an *XSRF-TOKEN cookie* / CSRF token for example)

There is a risk if you answered yes to any of those questions.
