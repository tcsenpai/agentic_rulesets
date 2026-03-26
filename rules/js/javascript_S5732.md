# Disabling content security policy frame-ancestors directive is security-sensitive

**Key:** `javascript:S5732`
**Type:** SECURITY_HOTSPOT
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Tags:** `cwe`, `express.js`

## Assess The Problem

## Ask Yourself Whether

- 
[Critical actions](https://en.wikipedia.org/wiki/Clickjacking#Clickjacking_categories) of the application are prone to clickjacking attacks
because a simple click on a link or a button can trigger them.

There is a risk if you answered yes to this question.

## Root Cause

[Clickjacking](https://en.wikipedia.org/wiki/Clickjacking) attacks occur when an attacker try to trick an user to click on certain
buttons/links of a legit website. This attack can take place with malicious HTML frames well hidden in an attacker website.

For instance, suppose a safe and authentic page of a social network (https://socialnetworkexample.com/makemyprofilpublic) which allows an user to
change the visibility of his profile by clicking on a button. This is a critical feature with high privacy concerns. Users are generally well informed
on the social network of the consequences of this action. An attacker can trick users, without their consent, to do this action with the below
embedded code added on a malicious website:

```

<html>
<b>Click on the button below to win 5000$</b>
<br>
<iframe src="https://socialnetworkexample.com/makemyprofilpublic" width="200" height="200"></iframe>
</html>

```

Playing with the size of the iframe it’s sometimes possible to display only the critical parts of a page, in this case the button of the
*makemyprofilpublic* page.

## How To Fix

## Recommended Secure Coding Practices

Implement content security policy *frame-ancestors* directive which is supported by all modern browsers and will specify the origins of
frame allowed to be loaded by the browser (this directive deprecates [X-Frame-Options](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Frame-Options)).

## Sensitive Code Example

In Express.js application the code is sensitive if the [helmet-csp](https://www.npmjs.com/package/helmet-csp) or [helmet](https://www.npmjs.com/package/helmet) middleware is used without the `frameAncestors` directive (or if
`frameAncestors` is set to `'none'`):

```

const express = require('express');
const helmet = require('helmet');

let app = express();

app.use(
  helmet.contentSecurityPolicy({
    directives: {
      // other directives
      frameAncestors: ["'none'"] // Sensitive: frameAncestors  is set to none
    }
  })
);

```

## Compliant Solution

In Express.js application a standard way to implement CSP frame-ancestors directive is the [helmet-csp](https://www.npmjs.com/package/helmet-csp) or [helmet](https://www.npmjs.com/package/helmet) middleware:

```

const express = require('express');
const helmet = require('helmet');

let app = express();

app.use(
  helmet.contentSecurityPolicy({
    directives: {
      // other directives
      frameAncestors: ["'example.com'"] // Compliant
    }
  })
);

```

## See

- 
OWASP - [Top 10 2021 Category A4 - Insecure Design](https://owasp.org/Top10/A04_2021-Insecure_Design/)

- 
OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

- 
OWASP - [Top 10 2017 Category A6 - Security Misconfiguration](https://owasp.org/www-project-top-ten/2017/A6_2017-Security_Misconfiguration)

- 
[OWASP Cheat Sheets](https://cheatsheetseries.owasp.org/cheatsheets/Clickjacking_Defense_Cheat_Sheet.html) - Clickjacking Defense Cheat
Sheet

- 
[developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy/frame-ancestors) -
Frame-ancestors

- 
[developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/CSP) - Content Security Policy (CSP)

- 
CWE - [CWE-451 - User Interface (UI) Misrepresentation of Critical Information](https://cwe.mitre.org/data/definitions/451)

- 
[w3.org](https://www.w3.org/TR/CSP3/) - Content Security Policy Level 3
