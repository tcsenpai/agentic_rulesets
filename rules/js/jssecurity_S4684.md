# Database Operations should not be vulnerable to mass assignment

**Key:** `jssecurity:S4684`
**Type:** VULNERABILITY
**Severity:** CRITICAL
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** jssecurity

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **SECURITY**: HIGH

**Tags:** `cwe`

## How To Fix

#### Noncompliant code example

```

const express = require('express');
const UserModel = require('./models/user');

const app = express();
app.use(express.json());

app.post('/register', async (req, res) => {
  const user = new UserModel(req.body); // Noncompliant
  await user.save();
  res.json(user);
});

```

#### Compliant solution

```

const express = require('express');
const UserModel = require('./models/user');

const app = express();
app.use(express.json());

app.post('/register', async (req, res) => {
  const { username, email, password } = req.body;
  const user = new UserModel({ username, email, password });
  await user.save();
  res.json(user);
});

```

### How does this work?

The fix applies an allowlist approach: instead of forwarding the entire `req.body` to Mongoose, only the fields that the endpoint is
designed to accept are destructured and passed explicitly. This ensures that sensitive schema properties such as `role`,
`isAdmin`, or any other internal field cannot be set by an external request, even if the attacker adds them to the payload. Each route
explicitly declares which fields are writable, making the data contract between client and server clear and auditable.

## Root Cause

Because the application does not enforce which fields are writable, an attacker can craft a request containing any document property, including
those that are meant to be managed exclusively by the server. Fields controlling authorization, ownership, workflow state, or internal identifiers all
become externally settable through a single unfiltered write operation.

### What is the potential impact?

Attackers could forge malicious HTTP requests that will alter unexpected properties of persistent objects. This can lead to unauthorized
modifications of the entity’s state. This is known as a **mass assignment** attack.

Depending on the affected objects and properties, the consequences can vary.

#### Privilege escalation

If the affected object is used to store the client’s identity or permissions, the attacker could alter it to change their entitlement on the
application. This can lead to horizontal or vertical privilege escalation.

#### Security checks bypass

Because persistent objects are modified directly without prior logic, attackers could exploit this issue to bypass security measures otherwise
enforced by the application. For example, an attacker might be able to change their e-mail address to an invalid one by directly setting it without
going through the application’s email validation process.

The same could also apply to passwords that attackers could change without complexity validation or knowledge of their current value.

## Resources

### Documentation

  - OWASP - [Mass Assignment Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html)

### Standards

  - OWASP - [Top 10 2021 - Category A8 - Software and Data Integrity
  Failures](https://owasp.org/Top10/A08_2021-Software_and_Data_Integrity_Failures/)

  - OWASP - [Top 10 2017 - Category A5 - Broken Access
  Control](https://owasp.org/www-project-top-ten/2017/A5_2017-Broken_Access_Control)

  - CWE - [CWE-915 - Improperly Controlled Modification of Dynamically-Determined Object
  Attributes](https://cwe.mitre.org/data/definitions/915)

## Introduction

Mass assignment occurs when a framework automatically binds user-controlled input to objects that are directly persisted to a database backend. If
the application does not restrict which fields are writable, an attacker can inject additional properties into a request to overwrite sensitive
data—such as authorization levels, ownership, or workflow states. This lack of filtering allows internal server-managed properties to be externally
modified through a single, unfiltered write operation.
