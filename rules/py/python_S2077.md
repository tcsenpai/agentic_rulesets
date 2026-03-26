# Formatting SQL queries is security-sensitive

**Key:** `python:S2077`
**Type:** SECURITY_HOTSPOT
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Tags:** `bad-practice`, `cwe`, `sql`

## Assess The Problem

## Ask Yourself Whether

  - Some parts of the query come from untrusted values (like user inputs).

  - The query is repeated/duplicated in other parts of the code.

  - The application must support different types of relational databases.

There is a risk if you answered yes to any of those questions.

## How To Fix

## Recommended Secure Coding Practices

  - Use [parameterized queries, prepared statements,
  or stored procedures](https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html) and bind variables to SQL query parameters.

  - Consider using ORM frameworks if there is a need to have an abstract layer to access data.

## Sensitive Code Example

```

from django.db import models
from django.db import connection
from django.db import connections
from django.db.models.expressions import RawSQL

value = input()

class MyUser(models.Model):
    name = models.CharField(max_length=200)

def query_my_user(request, params, value):
    with connection.cursor() as cursor:
        cursor.execute("{0}".format(value))  # Sensitive

    # https://docs.djangoproject.com/en/2.1/ref/models/expressions/#raw-sql-expressions

    RawSQL("select col from %s where mycol = %s and othercol = " + value, ("test",))  # Sensitive

    # https://docs.djangoproject.com/en/2.1/ref/models/querysets/#extra

    MyUser.objects.extra(
        select={
            'mycol':  "select col from sometable here mycol = %s and othercol = " + value}, # Sensitive
           select_params=(someparam,),
        },
    )

```

## Compliant Solution

```

cursor = connection.cursor(prepared=True)
sql_insert_query = """ select col from sometable here mycol = %s and othercol = %s """

select_tuple = (1, value)

cursor.execute(sql_insert_query, select_tuple) # Compliant, the query is parameterized
connection.commit()

```

## See

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-89 - Improper Neutralization of Special Elements used in an SQL Command](https://cwe.mitre.org/data/definitions/89)

  - Derived from FindSecBugs rules [Potential SQL/JPQL Injection
  (JPA)](https://h3xstream.github.io/find-sec-bugs/bugs.htm#SQL_INJECTION_JPA), [Potential SQL/JDOQL Injection (JDO)](https://h3xstream.github.io/find-sec-bugs/bugs.htm#SQL_INJECTION_JDO), [Potential SQL/HQL Injection (Hibernate)](https://h3xstream.github.io/find-sec-bugs/bugs.htm#SQL_INJECTION_HIBERNATE)

## Root Cause

Formatted SQL queries can be difficult to maintain, debug and can increase the risk of SQL injection when concatenating untrusted values into the
query. However, this rule doesn’t detect SQL injections (unlike rule [S3649](/organizations/kynesyslabs/rules?open=python%3AS3649&rule_key=python%3AS3649)), the goal is only to highlight complex/formatted
queries.
