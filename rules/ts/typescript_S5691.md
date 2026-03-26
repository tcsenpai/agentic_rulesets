# Statically serving hidden files is security-sensitive

**Key:** `typescript:S5691`
**Type:** SECURITY_HOTSPOT
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `cwe`, `express.js`

## How To Fix

## Recommended Secure Coding Practices

- 
Disable the serving of hidden files.

## Sensitive Code Example

[Express.js serve-static](https://www.npmjs.com/package/serve-static) middleware:

```

let serveStatic = require("serve-static");
let app = express();
let serveStaticMiddleware = serveStatic('public', { 'index': false, 'dotfiles': 'allow'});   // Sensitive
app.use(serveStaticMiddleware);

```

## Compliant Solution

[Express.js serve-static](https://www.npmjs.com/package/serve-static) middleware:

```

let serveStatic = require("serve-static");
let app = express();
let serveStaticMiddleware = serveStatic('public', { 'index': false, 'dotfiles': 'ignore'});   // Compliant: ignore or deny are recommended values
let serveStaticDefault = serveStatic('public', { 'index': false});   // Compliant: by default, "dotfiles" (file or directory that begins with a dot) are not served (with the exception that files within a directory that begins with a dot are not ignored), see serve-static module documentation
app.use(serveStaticMiddleware);

```

## See

- 
OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

- 
[github.com/mtojek/go-url-fuzzer](https://github.com/mtojek/go-url-fuzzer) - Discover hidden files and directories on a web server.

- 
OWASP - [Top 10 2017 Category A6 - Security Misconfiguration](https://owasp.org/www-project-top-ten/2017/A6_2017-Security_Misconfiguration)

- 
CWE - [CWE-538 - File and Directory Information Exposure](https://cwe.mitre.org/data/definitions/538)

## Assess The Problem

## Ask Yourself Whether

- 
Hidden files may have been inadvertently uploaded to the static server’s public directory and it accepts requests to hidden files.

- 
There is no business use cases linked to serve files in `.name` format but the server is not configured to reject requests to this type of
files.

There is a risk if you answered yes to any of those questions.

## Root Cause

Hidden files are created automatically by many tools to save user-preferences, well-known examples are `.profile`, `.bashrc`,
`.bash_history` or .`git`. To simplify the view these files are not displayed by default using operating system commands like
`ls`.

Outside of the user environment, hidden files are sensitive because they are used to store privacy-related information or even hard-coded
secrets.
