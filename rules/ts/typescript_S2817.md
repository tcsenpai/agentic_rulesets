# Web SQL databases should not be used

**Key:** `typescript:S2817`
**Type:** VULNERABILITY
**Severity:** BLOCKER
**Status:** DEPRECATED
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **SECURITY**: BLOCKER

**Tags:** `type-dependent`

## Resources

- 
OWASP - [Top 10 2017 Category A3 - Sensitive Data Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

## Introduction

This rule is deprecated, and will eventually be removed.

## Root Cause

The Web SQL Database standard never saw the light of day. It was first formulated, then deprecated by the W3C and was only implemented in some
browsers. (It is not supported in Firefox or IE.)

Further, the use of a Web SQL Database poses security concerns, since you only need its name to access such a database.

### Noncompliant code example

```

var db = window.openDatabase("myDb", "1.0", "Personal secrets stored here", 2*1024*1024);  // Noncompliant

```
