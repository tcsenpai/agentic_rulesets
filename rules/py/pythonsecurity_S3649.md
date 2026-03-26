# Database queries should not be vulnerable to injection attacks

**Key:** `pythonsecurity:S3649`
**Type:** VULNERABILITY
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonsecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: BLOCKER

**Tags:** `cwe`, `sql`

## Resources

### Articles & blog posts

  - [SonarSource, Exploiting Hibernate Injections](https://blog.sonarsource.com/exploiting-hibernate-injections/)

  - [OWASP, SQL Injection Prevention Cheat
  Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-89 - Improper Neutralization of Special Elements used in an SQL Command](https://cwe.mitre.org/data/definitions/89)

  - [CERT, IDS00-J.](https://wiki.sei.cmu.edu/confluence/x/ITdGBQ) - Prevent SQL injection

  - STIG Viewer - [Application Security and
  Development: V-222607](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222607) - The application must not be vulnerable to SQL Injection.

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.

## Root Cause

Database injections (such as SQL injections) occur in an application when the application retrieves data from a user or a third-party service and
inserts it into a database query without sanitizing it first.

If an application contains a database query that is vulnerable to injections, it is exposed to attacks that target any database where that query is
used.

A user with malicious intent is able to modify the existing query to change its logic to a malicious one.

After creating the malicious request, the attacker can attack the databases affected by this vulnerability without relying on any
pre-requisites.

### What is the potential impact?

In the context of a web application that is vulnerable to SQL injection:
  

  After discovering the injection, attackers inject data into the vulnerable field to execute malicious commands in the affected databases.

Below are some real-world scenarios that illustrate some impacts of an attacker exploiting the vulnerability.

#### Identity spoofing and data manipulation

A malicious database query enables privilege escalation or direct data leakage from one or more databases. This threat is the most widespread
impact.

#### Data deletion and denial of service

The malicious query makes it possible for the attacker to delete data in the affected databases.
  

  This threat is particularly insidious if the attacked organization does not maintain a disaster recovery plan (DRP).

#### Chaining DB injections with other vulnerabilities

Attackers who exploit SQL injections rely on other vulnerabilities to maximize their profits.
  

  Most of the time, organizations overlook some defense in depth measures because they assume attackers cannot reach certain points in the
  infrastructure. This misbehavior can lead to multiple attacks with great impact:

  - When secrets are stored unencrypted in databases: Secrets can be exfiltrated and lead to compromise of other components.

  - If server-side OS and/or database permissions are misconfigured, injection can lead to remote code execution (RCE).
    

        - See [our article on this topic](https://blog.sonarsource.com/exploiting-hibernate-injections/)

## How To Fix (SQLAlchemy)

The following code is an example of an overly simple data retrieval function. It is vulnerable to SQL injection because user-controlled data is
inserted directly into a query string: The application assumes that incoming data always has a specific range of characters and ignores that some
characters may change the query logic to a malicious one.

In this particular case, the query can be exploited with the following string:

```

' OR '1'='1

```

Using the UNION clause, an attacker would also be able to perform queries against other tables and combine the returned data within the same query
result.

#### Noncompliant code example

```

from flask import request
import sqlalchemy

@app.route('/example')
def get_users():
    user = request.args["user"]
    engine = sqlalchemy.create_engine(connection_string)
    conn = engine.connect()

    conn.execute("SELECT user FROM users WHERE user = '" + user + "'") # Noncompliant

```

#### Compliant solution

```

from flask import request
import sqlalchemy

@app.route('/example')
def get_users():
    user = request.args["user"]
    engine = sqlalchemy.create_engine(connection_string)
    metadata = sqlalchemy.MetaData(bind=conn, reflect=True)
    users = metadata.tables['users']
    conn = engine.connect()

    sql = users.select().where(users.c.user == user)
    conn.execute(sql)

```

### How does this work?

#### Use secure APIs

Some frameworks provide a database abstraction layer that frees the developers from sanitizing or writing prepared statements.

These provided APIs can be described as "secure by design".
  

  By providing a builder pattern with parameter binding behind the scenes, `SQLAlchemy` can be called "secure by design" as it adds
  multiple layers of security to the code while keeping the codebase shorter.

**Note**: These types of APIs can also provide "raw" functions or equivalents. These functions allow developers to create complex
queries using the user-friendly builder pattern.
  

  These methods should be considered unsafe and should not be used with untrusted data. For example, `SQLAlchemy` exposes
  `sqlalchemy.text()` that is prone to injections.

## How To Fix (Python SQLite)

The following code is an example of an overly simple data retrieval function. It is vulnerable to SQL injection because user-controlled data is
inserted directly into a query string: The application assumes that incoming data always has a specific range of characters and ignores that some
characters may change the query logic to a malicious one.

In this particular case, the query can be exploited with the following string:

```

' OR '1'='1

```

Using the UNION clause, an attacker would also be able to perform queries against other tables and combine the returned data within the same query
result.

#### Noncompliant code example

```

from flask import request

@app.route('/example')
def get_users():
    user = request.args["user"]
    sql = """SELECT user FROM users WHERE user = \'%s\'"""

    conn = sqlite3.connect('example')
    conn.cursor().execute(sql % (user)) # Noncompliant

```

#### Compliant solution

```

from flask import request

@app.route('/example')
def get_users():
    user = request.args["user"]
    sql = """SELECT user FROM users WHERE user = (?)"""
    value = (user,)

    conn = sqlite3.connect('example')
    conn.cursor().execute(sql, value)

```

### How does this work?

#### Use prepared statements

As a rule of thumb, the best approach to protect against injections is to systematically ensure that untrusted data cannot break out of an
interpreted context.

For database queries, prepared statements are a natural mechanism to achieve this due to their internal workings.
  

  Here is an example with the following query string (Java SE syntax):

```

SELECT * FROM users WHERE user = ? AND pass = ?

```

**Note: Placeholders may take different forms, depending on the library used. For the above example, the question mark symbol '?' was used as
a placeholder.**

When a prepared statement is used by an application, the database server compiles the query logic even before the application passes the literals
corresponding to the placeholders to the database.
  

  Some libraries expose a `prepareStatement` function that explicitly does so, and some do not - because they do it transparently.

The compiled code that contains the query logic also includes the placeholders: they serve as parameters.

After compilation, the query logic is frozen and cannot be changed.
  

  So when the application passes the literals that replace the placeholders, they are not considered application logic by the database.

Consequently, the database server prevents the dynamic literals of a prepared statement from affecting the underlying query, and thus sanitizes
them.

On the other hand, the application does not automatically sanitize third-party data (for example, user-controlled data) inserted directly into a
query. An attacker who controls this third-party data can cause the database to execute malicious code.

## How To Fix (databases)

The following code is an example of an overly simple data retrieval function. It is vulnerable to SQL injection because user-controlled data is
inserted directly into a query string: The application assumes that incoming data always has a specific range of characters and ignores that some
characters may change the query logic to a malicious one.

In this particular case, the query can be exploited with the following string:

```

' OR '1'='1

```

Using the UNION clause, an attacker would also be able to perform queries against other tables and combine the returned data within the same query
result.

#### Noncompliant code example

```

from fastapi import APIRouter
router = APIRouter()

@router.get('/example')
async def  get_users(user: str):
    await database.fetch_all("SELECT user FROM users WHERE user = '" + user + "'") # Noncompliant

```

#### Compliant solution

```

from fastapi import APIRouter
router = APIRouter()

@router.get('/example')
async def  get_users(user: str):
    await database.fetch_all("SELECT user FROM users WHERE user = :user", values={'user':user}) # Compliant

```

### How does this work?

#### Use prepared statements

As a rule of thumb, the best approach to protect against injections is to systematically ensure that untrusted data cannot break out of an
interpreted context.

For database queries, prepared statements are a natural mechanism to achieve this due to their internal workings.
  

  Here is an example with the following query string (Java SE syntax):

```

SELECT * FROM users WHERE user = ? AND pass = ?

```

**Note: Placeholders may take different forms, depending on the library used. For the above example, the question mark symbol '?' was used as
a placeholder.**

When a prepared statement is used by an application, the database server compiles the query logic even before the application passes the literals
corresponding to the placeholders to the database.
  

  Some libraries expose a `prepareStatement` function that explicitly does so, and some do not - because they do it transparently.

The compiled code that contains the query logic also includes the placeholders: they serve as parameters.

After compilation, the query logic is frozen and cannot be changed.
  

  So when the application passes the literals that replace the placeholders, they are not considered application logic by the database.

Consequently, the database server prevents the dynamic literals of a prepared statement from affecting the underlying query, and thus sanitizes
them.

On the other hand, the application does not automatically sanitize third-party data (for example, user-controlled data) inserted directly into a
query. An attacker who controls this third-party data can cause the database to execute malicious code.
