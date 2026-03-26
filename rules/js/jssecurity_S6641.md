# Connection strings should not be vulnerable to injection attacks

**Key:** `jssecurity:S6641`
**Type:** VULNERABILITY
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** ALL
**Repository:** jssecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: MEDIUM

**Tags:** `cwe`

## Introduction

Database connection strings control how an application connects to a database. They include information such as the location of the database, how
to authenticate with the database, and how the connection should be secured.

The insertion of user-supplied values into a connection string can allow external control of these database connections.

## Root Cause

Connection strings contain a series of parameters that are structured as key/value pairs, similar to `key1=value1;key2=value2`.

If an attacker can control values that are inserted into the connection string, they may be able to insert additional parameters. These additional
parameters can override values that were supplied earlier in the connection string.

### What is the potential impact?

An attacker can use specially-crafted values to change how the database connection is made. These values can add new parameters to the connection
string, or can override parameters that had already been specified.

#### Escalation of privilege

Some database servers allow authentication via an OS user account instead of a username and password. The database connection is authenticated as
the user running the application. When this authentication mode is used, any username or password in the connection string are ignored.

If an attacker can force the use of this authentication mode, the connection will be made as the user that the web application is running under.
This will often be the `LocalSystem` or `NetworkService` account on Windows. Such accounts are often given a high level of
privileges on the database server.

#### Credential theft

If an attacker can change the database server in the connection string, they can have the web application connect to a server that they control.
The web application will then authenticate with that server, allowing those credentials to be stolen.

#### Bypassing data validation

Many web applications implicitly trust data that’s stored in the database. The data is validated before it is stored, so no additional validation
is performed when that data is loaded.

If an attacker can change the database server in the connection string, they can have the web application connect to a database server that they
control. Invalid data in this database could be passed to other services or systems, or could be used to trigger other bugs and logic flaws in the web
application.

#### Network traffic sniffing

The connection string can control how the connection to the database server is secured. For example, it can control whether connections to
Microsoft SQL Server use transport layer security (TLS).

If an attacker can disable these network security measures and they have some way to monitor traffic between the web server and the database
server, they will be able to see all information that’s written to and read from the database.

## How To Fix (PostgreSQL)

When using the `pg` library to connect to PostgreSQL, user-supplied values should not be used in connection parameters, especially the
host.

Connection configuration must come from environment variables or secure configuration files, never from user input.

#### Noncompliant code example

In this example, the database host is taken from user input and directly embedded into the connection string:

```

const { Client } = require('pg');

const host = req.query.host;   // User input
const client = new Client({
  connectionString: `postgresql://myuser:mypass@${host}:5432/mydb`   // Noncompliant
});

client.connect();

```

In this example, the database configuration parameters are taken from user input and passed to the Client constructor:

```

const { Client } = require('pg');

const host = req.query.host;   // User input
const client = new Client({
  host: host,   // Noncompliant
  database: 'mydb',
  user: 'myuser',
  // ...
});

client.connect();

```

#### Compliant solution

In the compliant solutions, the database host comes from environment variables instead of user input:

```

const { Client } = require('pg');

const host = process.env.DB_HOST || 'db.example.com';   // Environment variable
const client = new Client({
  connectionString: `postgresql://myuser:mypass@${host}:5432/mydb`   // Compliant
});

client.connect();

```

```

const { Client } = require('pg');

const host = process.env.DB_HOST || 'db.example.com';   // Environment variable
const client = new Client({
  host: host,   // Compliant
  database: 'mydb',
  user: 'myuser',
  // ...
});

client.connect();

```

### How does this work?

The compliant solution stores the connection string in an environment variable or configuration, rather than accepting it from user input. This
prevents any possibility of connection string injection.

If different connection endpoints are required, use a configuration file or environment variables to manage them. Never accept connection string
components from user input.

## Resources

### Documentation

  - Microsoft - [Connection string syntax](https://learn.microsoft.com/en-us/dotnet/framework/data/adonet/connection-string-syntax)

### Standards

  - CWE - [CWE-15 - External Control of System or Configuration Setting](https://cwe.mitre.org/data/definitions/15)

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.
