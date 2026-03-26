# Forwarding client IP address is security-sensitive

**Key:** `typescript:S5759`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `express.js`, `privacy`

## How To Fix

## Recommended Secure Coding Practices

User IP address should not be forwarded unless the application needs it, as part of an authentication, authorization scheme or log management for
examples.

## Sensitive Code Example

[node-http-proxy](https://github.com/http-party/node-http-proxy)

```

var httpProxy = require('http-proxy');

httpProxy.createProxyServer({target:'http://localhost:9000', xfwd:true}) // Noncompliant
  .listen(8000);

```

[http-proxy-middleware](https://github.com/chimurai/http-proxy-middleware)

```

var express = require('express');

const { createProxyMiddleware } = require('http-proxy-middleware');

const app = express();

app.use('/proxy', createProxyMiddleware({ target: 'http://localhost:9000', changeOrigin: true, xfwd: true })); // Noncompliant
app.listen(3000);

```

## Compliant Solution

[node-http-proxy](https://github.com/http-party/node-http-proxy)

```

var httpProxy = require('http-proxy');

// By default xfwd option is false
httpProxy.createProxyServer({target:'http://localhost:9000'}) // Compliant
  .listen(8000);

```

[http-proxy-middleware](https://github.com/chimurai/http-proxy-middleware)

```

var express = require('express');

const { createProxyMiddleware } = require('http-proxy-middleware');

const app = express();

// By default xfwd option is false
app.use('/proxy', createProxyMiddleware({ target: 'http://localhost:9000', changeOrigin: true})); // Compliant
app.listen(3000);

```

## See

- 
OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

- 
OWASP - [Top 10 2017 Category A3 - Sensitive Data Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

- 
[developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Forwarded-For) - X-Forwarded-For

## Assess The Problem

## Ask Yourself Whether

- 
The web application uses reverse proxies or similar but doesn’t need to know the IP address of the user.

There is a risk if you answered yes to this question.

## Root Cause

Users often connect to web servers through HTTP proxies.

Proxy can be configured to forward the client IP address via the `X-Forwarded-For` or `Forwarded` HTTP headers.

IP address is a personal information which can identify a single user and thus impact his privacy.
