# Disabling strict HTTP no-referrer policy is security-sensitive

**Key:** `typescript:S5736`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `cwe`, `express.js`

## How To Fix

## Recommended Secure Coding Practices

Confidential information should not be set inside URLs (GET requests) of the application and a safe (ie: different from `unsafe-url` or
`no-referrer-when-downgrade`) [referrer-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Referrer-Policy)
header, to control how much information is included in the referer header, should be used.

## Sensitive Code Example

In Express.js application the code is sensitive if the [helmet](https://www.npmjs.com/package/helmet) `referrerPolicy`
middleware is disabled or used with `no-referrer-when-downgrade` or `unsafe-url`:

```

const express = require('express');
const helmet = require('helmet');

app.use(
  helmet.referrerPolicy({
    policy: 'no-referrer-when-downgrade' // Sensitive: no-referrer-when-downgrade is used
  })
);

```

## Compliant Solution

In Express.js application a secure solution is to user the [helmet](https://www.npmjs.com/package/helmet) referrer policy middleware set
to `no-referrer`:

```

const express = require('express');
const helmet = require('helmet');

let app = express();

app.use(
  helmet.referrerPolicy({
    policy: 'no-referrer' // Compliant
  })
);

```

## See

- 
OWASP - [Top 10 2021 Category A1 - Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/)

- 
OWASP - [Top 10 2017 Category A3 - Sensitive Data Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

- 
[developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Referrer-Policy) - Referrer-Policy

- 
[developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/Security/Referer_header:_privacy_and_security_concerns) - Referer
header: privacy and security concerns

- 
CWE - [CWE-200 - Exposure of Sensitive Information to an Unauthorized Actor](https://cwe.mitre.org/data/definitions/200)

## Assess The Problem

## Ask Yourself Whether

- 
Confidential information exists in URLs.

- 
Semantic of HTTP methods is not respected (eg: use of a GET method instead of POST when the state of the application is changed).

There is a risk if you answered yes to any of those questions.

## Root Cause

[HTTP header referer](https://en.wikipedia.org/wiki/HTTP_referer) contains a URL set by web browsers and used by applications to track
from where the user came from, it’s for instance a relevant value for web analytic services, but it can cause [serious privacy and security problems](https://developer.mozilla.org/en-US/docs/Web/Security/Referer_header:_privacy_and_security_concerns)
if the URL contains confidential information. Note that Firefox for instance, to prevent data leaks, [removes path
information](https://blog.mozilla.org/security/2018/01/31/preventing-data-leaks-by-stripping-path-information-in-http-referrers/) in the Referer header while browsing privately.

Suppose an e-commerce website asks the user his credit card number to purchase a product:

```

<html>
<body>
<form action="/valid_order" method="GET">
Type your credit card number to purchase products:
<input type=text id="cc" value="1111-2222-3333-4444">
<input type=submit>
</form>
</body>

```

When submitting the above HTML form, a HTTP GET request will be performed, the URL requested will be
https://example.com/valid_order?cc=1111-2222-3333-4444 with credit card number inside and it’s obviously not secure for these reasons:

- 
URLs are stored in the history of browsers.

- 
URLs could be accidentally shared when doing copy/paste actions.

- 
URLs can be stolen if a malicious person looks at the computer screen of an user.

In addition to these threats, when further requests will be performed from the  "valid_order" page with a simple legitimate embedded script like
that:

```

<script src="https://webanalyticservices_example.com/track">

```

The referer header which contains confidential information will be send to a third party web analytic service and cause privacy issue:

```

GET /track HTTP/2.0
Host: webanalyticservices_example.com
Referer: https://example.com/valid_order?cc=1111-2222-3333-4444

```
