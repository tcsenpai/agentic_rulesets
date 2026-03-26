# Having a permissive Cross-Origin Resource Sharing policy is security-sensitive

**Key:** `typescript:S5122`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `cwe`, `express.js`

## How To Fix

## Recommended Secure Coding Practices

- 
The `Access-Control-Allow-Origin` header should be set only for a trusted origin and for specific resources.

- 
Allow only selected, trusted domains in the `Access-Control-Allow-Origin` header. Prefer whitelisting domains over blacklisting or allowing
any domain (do not use * wildcard nor blindly return the `Origin` header content without any checks).

## Sensitive Code Example

[nodejs http](https://nodejs.org/api/http.html) built-in module:

```

const http = require('http');
const srv = http.createServer((req, res) => {
  res.writeHead(200, { 'Access-Control-Allow-Origin': '*' }); // Sensitive
  res.end('ok');
});
srv.listen(3000);

```

[Express.js](https://www.npmjs.com/package/express) framework with [cors middleware](https://www.npmjs.com/package/cors):

```

const cors = require('cors');

let app1 = express();
app1.use(cors()); // Sensitive: by default origin is set to *

let corsOptions = {
  origin: '*' // Sensitive
};

let app2 = express();
app2.use(cors(corsOptions));

```

User-controlled origin:

```

function (req, res) {
  const origin = req.headers.origin;
  res.setHeader('Access-Control-Allow-Origin', origin); // Sensitive
};

```

## Compliant Solution

[nodejs http](https://nodejs.org/api/http.html) built-in module:

```

const http = require('http');
const srv = http.createServer((req, res) => {
  res.writeHead(200, { 'Access-Control-Allow-Origin': 'trustedwebsite.com' }); // Compliant
  res.end('ok');
});
srv.listen(3000);

```

[Express.js](https://www.npmjs.com/package/express) framework with [cors middleware](https://www.npmjs.com/package/cors):

```

const cors = require('cors');

let corsOptions = {
  origin: 'trustedwebsite.com' // Compliant
};

let app = express();
app.use(cors(corsOptions));

```

User-controlled origin validated with an allow-list:

```

function (req, res) {
  const origin = req.headers.origin;

  if (origin === 'trustedwebsite.com') {
    res.setHeader('Access-Control-Allow-Origin', origin);
  }
};

```

## See

- 
OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

- 
OWASP - [Top 10 2021 Category A7 - Identification and
Authentication Failures](https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/)

- 
[developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS) - CORS

- 
[developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/Security/Same-origin_policy) - Same origin policy

- 
OWASP - [Top 10 2017 Category A6 - Security Misconfiguration](https://owasp.org/www-project-top-ten/2017/A6_2017-Security_Misconfiguration)

- 
[OWASP HTML5 Security Cheat
Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html#cross-origin-resource-sharing) - Cross Origin Resource Sharing

- 
CWE - [CWE-346 - Origin Validation Error](https://cwe.mitre.org/data/definitions/346)

- 
CWE - [CWE-942 - Overly Permissive Cross-domain Whitelist](https://cwe.mitre.org/data/definitions/942)

## Assess The Problem

## Ask Yourself Whether

- 
You don’t trust the origin specified, example:  `Access-Control-Allow-Origin: untrustedwebsite.com`.

- 
Access control policy is entirely disabled: `Access-Control-Allow-Origin: *`

- 
Your access control policy is dynamically defined by a user-controlled input like [`origin`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Origin) header.

There is a risk if you answered yes to any of those questions.

## Root Cause

Having a permissive Cross-Origin Resource Sharing policy is security-sensitive. It has led in the past to the following vulnerabilities:

- 
[CVE-2018-0269](https://www.cve.org/CVERecord?id=CVE-2018-0269)

- 
[CVE-2017-14460](https://www.cve.org/CVERecord?id=CVE-2017-14460)

[Same origin policy](https://developer.mozilla.org/en-US/docs/Web/Security/Same-origin_policy) in browsers prevents, by default and for
security-reasons, a javascript frontend to perform a cross-origin HTTP request to a resource that has a different origin (domain, protocol, or port)
from its own. The requested target can append additional HTTP headers in response, called [CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS), that act like directives for the browser and change the access control policy
/ relax the same origin policy.
