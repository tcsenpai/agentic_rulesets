# Creating cookies without the "secure" flag is security-sensitive

**Key:** `javascript:S2092`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Tags:** `cwe`, `express.js`, `privacy`

## How To Fix

## Recommended Secure Coding Practices

- 
It is recommended to use `HTTPs` everywhere so setting the `secure` flag to *true* should be the default behaviour when
creating cookies.

- 
Set the `secure` flag to *true* for session-cookies.

## Sensitive Code Example

[cookie-session](https://www.npmjs.com/package/cookie-session) module:

```

let session = cookieSession({
  secure: false,// Sensitive
});  // Sensitive

```

[express-session](https://www.npmjs.com/package/express-session) module:

```

const express = require('express');
const session = require('express-session');

let app = express();
app.use(session({
  cookie:
  {
    secure: false // Sensitive
  }
}));

```

[cookies](https://www.npmjs.com/package/cookies) module:

```

let cookies = new Cookies(req, res, { keys: keys });

cookies.set('LastVisit', new Date().toISOString(), {
  secure: false // Sensitive
}); // Sensitive

```

[csurf](https://www.npmjs.com/package/csurf) module:

```

const cookieParser = require('cookie-parser');
const csrf = require('csurf');
const express = require('express');

let csrfProtection = csrf({ cookie: { secure: false }}); // Sensitive

```

## Compliant Solution

[cookie-session](https://www.npmjs.com/package/cookie-session) module:

```

let session = cookieSession({
  secure: true,// Compliant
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
    secure: true // Compliant
  }
}));

```

[cookies](https://www.npmjs.com/package/cookies) module:

```

let cookies = new Cookies(req, res, { keys: keys });

cookies.set('LastVisit', new Date().toISOString(), {
  secure: true // Compliant
}); // Compliant

```

[csurf](https://www.npmjs.com/package/csurf) module:

```

const cookieParser = require('cookie-parser');
const csrf = require('csurf');
const express = require('express');

let csrfProtection = csrf({ cookie: { secure: true }}); // Compliant

```

## See

- 
OWASP - [Top 10 2021 Category A4 - Insecure Design](https://owasp.org/Top10/A04_2021-Insecure_Design/)

- 
OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

- 
OWASP - [Top 10 2017 Category A3 - Sensitive Data Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

- 
CWE - [CWE-311 - Missing Encryption of Sensitive Data](https://cwe.mitre.org/data/definitions/311)

- 
CWE - [CWE-315 - Cleartext Storage of Sensitive Information in a Cookie](https://cwe.mitre.org/data/definitions/315)

- 
CWE - [CWE-614 - Sensitive Cookie in HTTPS Session Without 'Secure' Attribute](https://cwe.mitre.org/data/definitions/614)

- 
STIG Viewer - [Application Security and
Development: V-222576](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222576) - The application must set the secure flag on session cookies.

## Assess The Problem

## Ask Yourself Whether

- 
the cookie is for instance a *session-cookie*  not designed to be sent over non-HTTPS communication.

- 
it’s not sure that the website contains [mixed content](https://developer.mozilla.org/en-US/docs/Web/Security/Mixed_content) or not
(ie HTTPS everywhere or not)

There is a risk if you answered yes to any of those questions.

## Root Cause

When a cookie is protected with the `secure` attribute set to *true* it will not be send by the browser over an unencrypted HTTP
request and thus cannot be observed by an unauthorized person during a man-in-the-middle attack.
