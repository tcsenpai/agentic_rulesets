# Allowing browsers to sniff MIME types is security-sensitive

**Key:** `javascript:S5734`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Tags:** `express.js`

## Root Cause

[MIME confusion](https://blog.mozilla.org/security/2016/08/26/mitigating-mime-confusion-attacks-in-firefox/) attacks occur when an
attacker successfully tricks a web-browser to interpret a resource as a different type than the one expected. To correctly interpret a resource
(script, image, stylesheet …​) web browsers look for the [Content-Type header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Type) defined in the HTTP response received from the
server, but often this header is not set or is set with an incorrect value. To avoid content-type mismatch and to provide the best user experience,
web browsers try to deduce the right content-type, generally by inspecting the content of the resources (the first bytes). This "guess mechanism" is
called [MIME type sniffing](https://en.wikipedia.org/wiki/Content_sniffing).

Attackers can take advantage of this feature when a website ("example.com" here) allows to upload arbitrary files. In that case, an attacker can
upload a malicious image *fakeimage.png* (containing malicious JavaScript code or [a polyglot content](https://docs.microsoft.com/fr-fr/archive/blogs/ieinternals/script-polyglots) file) such as:

```

<script>alert(document.cookie)</script>

```

When the victim will visit the website showing the uploaded image, the malicious script embedded into the image will be executed by web browsers
performing MIME type sniffing.

## How To Fix

## Recommended Secure Coding Practices

Implement [X-Content-Type-Options](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Content-Type-Options) header with
*nosniff* value (the only existing value for this header) which is supported by all modern browsers and will prevent browsers from performing
MIME type sniffing, so that in case of Content-Type header mismatch, the resource is not interpreted. For example within a <script> object
context, JavaScript MIME types are expected (like *application/javascript*) in the Content-Type header.

## Sensitive Code Example

In Express.js application the code is sensitive if, when using [helmet](https://www.npmjs.com/package/helmet), the `noSniff`
middleware is disabled:

```

const express = require('express');
const helmet = require('helmet');

let app = express();

app.use(
  helmet({
    noSniff: false, // Sensitive
  })
);

```

## Compliant Solution

When using `helmet` in an Express.js application, the `noSniff` middleware should be enabled (it is also done by
default):

```

const express = require('express');
const helmet= require('helmet');

let app = express();

app.use(helmet.noSniff());

```

## See

- 
OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

- 
OWASP - [Top 10 2017 Category A6 - Security Misconfiguration](https://owasp.org/www-project-top-ten/2017/A6_2017-Security_Misconfiguration)

- 
[developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Content-Type-Options) - X-Content-Type-Options

- 
[blog.mozilla.org](https://blog.mozilla.org/security/2016/08/26/mitigating-mime-confusion-attacks-in-firefox/) - Mitigating MIME Confusion
Attacks in Firefox

## Assess The Problem

## Ask Yourself Whether

- 
[Content-Type](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Type) header is not systematically set for all resources.

- 
Content of resources can be controlled by users.

There is a risk if you answered yes to any of those questions.
