# Standard outputs should not be used directly to log anything

**Key:** `javascript:S106`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** MODULAR (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `bad-practice`, `user-experience`

## Resources

- 
OWASP - [Top 10 2021 Category A9 - Security Logging and Monitoring
Failures](https://owasp.org/Top10/A09_2021-Security_Logging_and_Monitoring_Failures/)

- 
OWASP - [Top 10 2017 Category A3 - Sensitive Data Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-console](https://eslint.org/docs/latest/rules/no-console)

## Root Cause

In software development, logs serve as a record of events within an application, providing crucial insights for debugging.
When logging, it is essential to ensure that the logs are:

- 
easily accessible

- 
uniformly formatted for readability

- 
properly recorded

- 
securely logged when dealing with sensitive data

Those requirements are not met if a program directly writes to the standard outputs (e.g., console).
That is why defining and using a dedicated logger is highly recommended.

The following noncompliant code:

```

function doSomething() {
  // ...
  console.log("My Message");
  // ...
}

```

In `Node.js` could be replaced by the `winston` logging library:

```

const winston = require("winston");

const logger = winston.createLogger({
  level: "debug",
  format: winston.format.json(),
  transports: [new winston.transports.Console()],
});

function doSomething() {
  // ...
  logger.info("My Message");
  // ...
}

```
