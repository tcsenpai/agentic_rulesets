# Templates should not be constructed dynamically

**Key:** `typescript:S7790`
**Type:** VULNERABILITY
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: MEDIUM
- **MAINTAINABILITY**: LOW

**Tags:** `cwe`

## How To Fix

It is recommended to standardize on safe template-building practices.

Separate logic from presentation by passing dynamic data to templates through
a secure context or data-binding mechanism, rather than building the template
string itself.

#### Noncompliant code example

```

const pug = require('pug');

const pugTemplate = `
doctype html
html
  head
    title=${pageTitle}
  body
    ${userInput}
`;

const compiledFunction = pug.compile(pugTemplate); // Sensitive

compiledFunction();

```

## Compliant Solution

```

const pug = require('pug');

const pugTemplate = `
doctype html
html
  head
    title= pageTitle
  body
    h1= mainHeading
    p.message= message
`;

const compiledFunction = pug.compile(pugTemplate);

const templateData = {
  pageTitle: 'Safe Template Example',
  mainHeading: 'Welcome!',
  message: 'This content is passed securely as data to the template.'
};
compiledFunction(templateData);

```

## Root Cause

Constructing templates by dynamically inserting strings coming from third-party
sources is an anti-pattern which creates code that is brittle, difficult to
read, and challenging to debug.

Moreover, in the long run, this practice progressively increases the likelihood
of introducing **Server-Side Template Injections (SSTI)**, sometimes in complex
ways that are hard to detect.

An SSTI is the insertion of third-party data (like user data) within templates,
which enables attackers to execute arbitrary commands on the underlying
operating system.

## Resources

### Standards

- 
OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

- 
OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

- 
CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)
