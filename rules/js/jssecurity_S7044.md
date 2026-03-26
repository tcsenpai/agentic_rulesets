# Server-side requests should not be vulnerable to traversing attacks

**Key:** `jssecurity:S7044`
**Type:** VULNERABILITY
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** jssecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: MEDIUM

**Tags:** `cwe`

## How To Fix (Node.js)

The following code is vulnerable to SSRF as it performs an HTTP request to a URL partially defined by untrusted data.

#### Noncompliant code example

```

const axios = require('axios');
const express = require('express');

const app = express();

app.get('/example', async (req, res) => {
    const id = req.query.id;

    try {
        await axios.get(`https://example.com/user/${id}`); // Noncompliant
        res.send("OK");
    } catch (err) {
        console.error(err);
        res.send("ERROR");
    }
})

```

#### Compliant solution

```

const axios = require('axios');
const express = require('express');

const app = express();

app.get('/example', async (req, res) => {
    const id = encodeURIComponent(req.query.id);

    try {
        await axios.get(`https://example.com/user/?id=${id}`);
        res.send("OK");
    } catch (err) {
        console.error(err);
        res.send("ERROR");
    }
})

```

### How does this work?

#### URL-encoding

A common method to mitigate path traversal SSRF attacks involves URL-encoding user input prior to its incorporation into a URL. URL-encoding, or
percent-encoding, is a technique used to encode certain information within a Uniform Resource Identifier (URI). This is achieved by transforming
potentially malicious characters, such as `../`, into a safe encoded format that can be safely included in a URL without modifying the
intended path.

However, it is crucial to note that simply encoding the user input might not be sufficient in all cases due to varying behaviors of different
servers. Therefore, it is recommended to move the dynamic, user-controlled input from the actual path of the URL to the query string, if possible.
This further reduces the risk of path traversal, as the query string is less likely to be misinterpreted by the server as a directory traversal
command.

Note that [`encodeURI()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/encodeURI) does
not encode forward slashes and can therefore not prevent this vulnerability.

## Resources

### Standards

  - OWASP - [Top 10 2021 Category A10 - Server-Side Request
  Forgery (SSRF)](https://owasp.org/Top10/A10_2021-Server-Side_Request_Forgery_%28SSRF%29/)

  - OWASP - [Top 10 2017 Category A5 - Broken Access
  Control](https://owasp.org/www-project-top-ten/2017/A5_2017-Broken_Access_Control)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-918 - Server-Side Request Forgery (SSRF)](https://cwe.mitre.org/data/definitions/918)

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.

## Root Cause

Path Traversal Server-Side Request Forgery is a sub-class of Server-Side Request Forgery (SSRF). In this type of attack, the attacker manipulates
the path of the URL in the server-side request, rather than controlling the entire URL. This can lead to unauthorized access to endpoints or data by
altering the request path.

Path Traversal SSRF attacks are dangerous because they can exploit the server-side application’s ability to send requests to internal resources
that are typically inaccessible to external attackers. By manipulating the path, attackers can potentially gain access to sensitive information or
functionalities that should be protected.

### What is the potential impact?

The impact of SSRF vulnerabilities can vary greatly depending on the context in which the user input is used.

#### API Traversal

In a path traversal SSRF attack, the attacker can manipulate the path of the server-side request to traverse through different endpoints of an API.
This can lead to several potential impacts:

##### Unauthorized access to API endpoints

By manipulating the path of the server-side request, an attacker can potentially access API endpoints that are not intended to be publicly
accessible. This could include endpoints that provide access to sensitive data or functionality. Unauthorized access to these endpoints could lead to
data breaches or unauthorized actions being performed on the server.

##### Manipulation of API responses

If an attacker can manipulate the path of a server-side request to traverse to different API endpoints, they could potentially influence the
responses that the server sends back. This could lead to incorrect or misleading data being returned, which could have a variety of impacts depending
on the nature of the application and the data involved.
