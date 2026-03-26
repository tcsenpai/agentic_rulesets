# DOM XPath queries should not be vulnerable to injection attacks

**Key:** `jssecurity:S8378`
**Type:** VULNERABILITY
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** ALL
**Repository:** jssecurity

**Clean Code Attribute:** TRUSTWORTHY (RESPONSIBLE)

## Impacts

- **SECURITY**: MEDIUM
- **RELIABILITY**: LOW
- **MAINTAINABILITY**: LOW

**Tags:** `cwe`

## Root Cause

DOM-based XPath injection occurs when untrusted user input is directly incorporated into XPath queries executed on the client side. This
vulnerability allows attackers to manipulate XPath expressions to access unauthorized data, or extract sensitive information.

In the long run, this practice progressively increases the likelihood of introducing other DOM-based vulnerabilities, such as XSS or open
redirects.

## How To Fix

#### Noncompliant code example

```

const userInput = document.getElementById('searchInput').value;

const xpath = "//user[@name='" + userInput + "']";
const result = document.evaluate(xpath, document, null, // Noncompliant
    XPathResult.FIRST_ORDERED_NODE_TYPE, null);
const userNode = result.singleNodeValue;

```

#### Compliant solution

```

const userInput = document.getElementById('searchInput').value;

if (!/^[a-zA-Z0-9_]+$/.test(userInput)) {
    throw new Error('Invalid input');
}

const xpath = "//user[@name=" + userInput + "]";
const result = document.evaluate(xpath, document, null,
    XPathResult.FIRST_ORDERED_NODE_TYPE, null);
const userNode = result.singleNodeValue;

```

### How does this work?

As a rule of thumb, the best approach to protect against injections is to systematically ensure that untrusted data cannot break out of the
initially intended logic.

For DOM-based XPath injection in particular, consider whether XPath is necessary for your use case, as simpler DOM traversal methods may be
sufficient and safer. For example, DOM manipulation methods like `querySelector()` or `getElementById()`.

#### Validation

In case XPath parameterized queries are not available, the most secure way to protect against injections is to validate the input before using it
in an XPath query.

Input can be validated in multiple ways:

  - By checking against a list of authorized and secure strings that the application is allowed to use in a query.

  - By ensuring user input is restricted to a specific range of characters (e.g., the regex `/^[a-zA-Z0-9]*$/` only allows alphanumeric
  characters.)

  - By ensuring user input does not include any XPath metacharacters, such as `"`, `'`, `/`, `@`,
  `=`, `*`, `[`, `]`, `(` and `)`.

If user input is not considered valid, it should be rejected as it is unsafe.

In the example, a validation mechanism is applied to untrusted input to ensure it is strictly composed of alphabetic characters.

## Resources

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-643 - Improper Neutralization of Data within XPath Expressions](https://cwe.mitre.org/data/definitions/643)

  - STIG Viewer - [Application Security and
  Development: V-222608](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222608) - The application must not be vulnerable to XML-oriented attacks.

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.
