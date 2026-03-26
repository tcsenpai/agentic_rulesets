# Credentials should not be hard-coded

**Key:** `typescript:S2068`
**Type:** VULNERABILITY
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** TRUSTWORTHY (RESPONSIBLE)

## Impacts

- **SECURITY**: MEDIUM

**Tags:** `cwe`

## How To Fix

Credentials should be stored in a configuration file that is not committed to the code repository, in a database, or managed by your cloud
provider’s secrets management service. If a password is exposed in the source code, it must be changed immediately.

### Code Examples

#### Noncompliant code example

```

const mysql = require('mysql');

const connection = mysql.createConnection({
  host:'localhost',
  user: "admin",
  database: "project",
  password: "mypassword", // Noncompliant
  multipleStatements: true
});

connection.connect();

```

#### Compliant solution

```

const mysql = require('mysql');

const connection = mysql.createConnection({
  host: process.env.MYSQL_URL,
  user: process.env.MYSQL_USERNAME,
  password: process.env.MYSQL_PASSWORD,
  database: process.env.MYSQL_DATABASE
});
connection.connect();

```

## Resources

- 
OWASP - [Top 10 2021 Category A7 - Identification and
Authentication Failures](https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/)

- 
OWASP - [Top 10 2017 Category A2 - Broken Authentication](https://owasp.org/www-project-top-ten/2017/A2_2017-Broken_Authentication)

- 
CWE - [CWE-798 - Use of Hard-coded Credentials](https://cwe.mitre.org/data/definitions/798)

- 
CWE - [CWE-259 - Use of Hard-coded Password](https://cwe.mitre.org/data/definitions/259)

- 
Derived from FindSecBugs rule [Hard Coded Password](https://h3xstream.github.io/find-sec-bugs/bugs.htm#HARD_CODE_PASSWORD)

## Root Cause

Hard-coding credentials in source code or binaries makes it easy for attackers to extract sensitive information, especially in distributed or
open-source applications. This practice exposes your application to significant security risks.

This rule flags instances of hard-coded credentials used in database and LDAP connections. It looks for hard-coded credentials in connection
strings, and for variable names that match any of the patterns from the provided list.

In the past, it has led to the following vulnerabilities:

- 
[CVE-2019-13466](https://www.cve.org/CVERecord?id=CVE-2019-13466)

- 
[CVE-2018-15389](https://www.cve.org/CVERecord?id=CVE-2018-15389)

## Parameters

### `passwordWords`
Comma separated list of words identifying potential passwords.
- **Type:** STRING
- **Default:** `password,pwd,passwd,passphrase`
