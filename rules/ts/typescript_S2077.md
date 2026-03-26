# Formatting SQL queries is security-sensitive

**Key:** `typescript:S2077`
**Type:** SECURITY_HOTSPOT
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Tags:** `bad-practice`, `cwe`, `sql`, `type-dependent`

## How To Fix

## Recommended Secure Coding Practices

- 
Use [parameterized queries, prepared statements, or
stored procedures](https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html) and bind variables to SQL query parameters.

- 
Consider using ORM frameworks if there is a need to have an abstract layer to access data.

## Sensitive Code Example

```

// === MySQL ===
const mysql = require('mysql');
const mycon = mysql.createConnection({ host: host, user: user, password: pass, database: db });
mycon.connect(function(err) {
  mycon.query('SELECT * FROM users WHERE id = ' + userinput, (err, res) => {}); // Sensitive
});

// === PostgreSQL ===
const pg = require('pg');
const pgcon = new pg.Client({ host: host, user: user, password: pass, database: db });
pgcon.connect();
pgcon.query('SELECT * FROM users WHERE id = ' + userinput, (err, res) => {}); // Sensitive

```

## Compliant Solution

```

// === MySQL ===
const mysql = require('mysql');
const mycon = mysql.createConnection({ host: host, user: user, password: pass, database: db });
mycon.connect(function(err) {
  mycon.query('SELECT name FROM users WHERE id = ?', [userinput], (err, res) => {});
});

// === PostgreSQL ===
const pg = require('pg');
const pgcon = new pg.Client({ host: host, user: user, password: pass, database: db });
pgcon.connect();
pgcon.query('SELECT name FROM users WHERE id = $1', [userinput], (err, res) => {});

```

## Exceptions

This rule’s current implementation does not follow variables. It will only detect SQL queries which are formatted directly in the function
call.

```

const sql = 'SELECT * FROM users WHERE id = ' + userinput;
mycon.query(sql, (err, res) => {}); // Sensitive but no issue is raised.

```

## See

- 
OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

- 
OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

- 
CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

- 
CWE - [CWE-89 - Improper Neutralization of Special Elements used in an SQL Command](https://cwe.mitre.org/data/definitions/89)

- 
Derived from FindSecBugs rules [Potential SQL/JPQL Injection (JPA)](https://h3xstream.github.io/find-sec-bugs/bugs.htm#SQL_INJECTION_JPA),
[Potential SQL/JDOQL Injection (JDO)](https://h3xstream.github.io/find-sec-bugs/bugs.htm#SQL_INJECTION_JDO), [Potential SQL/HQL Injection (Hibernate)](https://h3xstream.github.io/find-sec-bugs/bugs.htm#SQL_INJECTION_HIBERNATE)

## Root Cause

Formatted SQL queries can be difficult to maintain, debug and can increase the risk of SQL injection when concatenating untrusted values into the
query. However, this rule doesn’t detect SQL injections (unlike rule [S3649](/organizations/kynesyslabs/rules?open=javascript%3AS3649&rule_key=javascript%3AS3649)), the goal is only to highlight complex/formatted queries.

## Assess The Problem

## Ask Yourself Whether

- 
Some parts of the query come from untrusted values (like user inputs).

- 
The query is repeated/duplicated in other parts of the code.

- 
The application must support different types of relational databases.

There is a risk if you answered yes to any of those questions.
