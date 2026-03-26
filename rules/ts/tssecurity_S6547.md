# Environment variables should not be defined from untrusted input

**Key:** `tssecurity:S6547`
**Type:** VULNERABILITY
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** tssecurity

**Clean Code Attribute:** TRUSTWORTHY (RESPONSIBLE)

## Impacts

- **SECURITY**: MEDIUM

**Tags:** `cwe`, `sans-top25-insecure`

## Resources

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-454 - External Initialization of Trusted Variables or Data Stores](https://cwe.mitre.org/data/definitions/454)

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.

## How To Fix

The following code is vulnerable to environment variable manipulation as it constructs the variables from untrusted data.

#### Noncompliant code example

The following code examples are vulnerable to environment variable injection because untrusted data is used to define environment variables without
proper validation.

```

const express = require('express');
const { spawn } = require('child_process');
const app = express();

app.get('/execute', (req, res) => {
    const libPath = req.query.library;

    const child = spawn('node', ['script.js'], {
        env: {
            "LD_PRELOAD": libPath
        }
    });
    child.stdout.pipe(res);
});

```

#### Compliant solution

```

const express = require('express');
const { spawn } = require('child_process');
const app = express();

function isValidLibrary(lib) {
    const allowedPaths = /^\/usr\/lib\/[a-zA-Z0-9_\-\.\/]+\.so(\.[0-9]+)?$/;
    return allowedPaths.test(lib);
}

app.get('/execute', (req, res) => {
    const libPath = req.query.library;

    if (!isValidLibrary(libPath)) {
        return res.status(400).send('Invalid configuration values');
    }

    const child = spawn('node', ['script.js'], {
        env: {
            "LD_PRELOAD": libPath
        }
    });
    child.stdout.pipe(res);
});

```

### How does this work?

#### Pre-Approved environment variables

Create a list of authorized and secure environment variables that you want the application to be able to use.
  

  If a user input does not match an entry in this list, it should be rejected because it is considered unsafe.

**Important note**: The application must do validation on the server side. Not on client-side front-ends.

## Root Cause

Environment variable injection occurs in an application when the application receives data from a user or a third-party service and, without
sanitizing it first, does the following:

  - Creates an environment variable based on the external data.

  - Inserts the external data into certain sensitive environment variables, such as `PATH` or `LD_PRELOAD`.
    
```

If an application uses environment variables that are vulnerable to injection, it is exposed
to a variety of attacks that aim to exploit supposedly safe environment variables, such as `PATH`.

```
 

A user with malicious intent carefully performs actions aimed at modifying or adding environment variables to profit from it.

### What is the potential impact?

When user-supplied values are used to manipulate environment variables, an attacker can supply carefully chosen values that cause the system to
behave unexpectedly.
  

  In some cases, the attacker can use this capability to execute arbitrary code on the server.

Below are some real-world scenarios that illustrate some impacts of an attacker exploiting the vulnerability.

#### Application-specific attacks

In this scenario, the attacker manages to inject an environment variable that is recognized and used by the remote system. For example, this could
be the secret of a particular cloud provider used in an environment variable, or `PATH`.

Depending on the application, the attacker can read or modify important data or perform unwanted actions.
  

  For example, injecting data into the `HTTP_PROXY` variable could lead to data leakage.

#### Application compromise

In the worst case, an attacker manages to inject an important environment variable such as `LD_PRELOAD` and execute code by overriding
trusted code.

Depending on the attacker, code execution can be used with different intentions:

  - Download the internal server’s data, most likely to sell it.

  - Modify data, install malware, and for instance, malware that mines cryptocurrencies.

  - Stop services or exhaust resources, for instance, with fork bombs.

This threat is particularly insidious if the attacked organization does not maintain a Disaster Recovery Plan (DRP).
