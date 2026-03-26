# A new session should be created during user authentication

**Key:** `typescript:S5876`
**Type:** VULNERABILITY
**Severity:** CRITICAL
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **SECURITY**: HIGH

**Tags:** `cwe`

## Introduction

An attacker may trick a user into using a predetermined session identifier. Consequently, this attacker can gain unauthorized access and
impersonate the user’s session. This kind of attack is called session fixation, and protections against it should not be disabled.

## Resources

### Documentation

- 
Express.js Documentation - [express-session](http://expressjs.com/en/resources/middleware/session.html)

### Articles & blog posts

- 
[Fixing Session Fixation](https://medium.com/passportjs/fixing-session-fixation-b2b68619c51d)

### Standards

- 
OWASP - [Top 10 2021 Category A7 - Identification and
Authentication Failures](https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/)

- 
OWASP - [Top 10 2017 Category A2 - Broken Authentication](https://owasp.org/www-project-top-ten/2017/A2_2017-Broken_Authentication)

- 
[OWASP Session Fixation](https://owasp.org/www-community/attacks/Session_fixation)

- 
CWE - [CWE-384 - Session Fixation](https://cwe.mitre.org/data/definitions/384)

- 
STIG Viewer - [Application Security and
Development: V-222579](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222579) - Applications must use system-generated session identifiers that protect against session fixation.

- 
STIG Viewer - [Application Security and
Development: V-222582](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222582) - The application must not re-use or recycle session IDs.

## Root Cause

Session fixation attacks take advantage of the way web applications manage session identifiers. Here’s how a session fixation attack
typically works:

- 
When a user visits a website or logs in, a session is created for them.

- 
This session is assigned a unique session identifier, stored in a cookie, in local storage, or through URL parameters.

- 
In a session fixation attack, an attacker tricks a user into using a predetermined session identifier controlled by the attacker. For example, the
attacker sends the victim an email containing a link with this predetermined session identifier.

- 
When the victim clicks on the link, the web application does not create a new session identifier but uses this identifier known to the attacker.

- 
At this point, the attacker can hijack and impersonate the victim’s session.

### What is the potential impact?

Session fixation attacks pose a significant security risk to web applications and their users. By exploiting this vulnerability, attackers can gain
unauthorized access to user sessions, potentially leading to various malicious activities. Some of the most relevant scenarios are the following:

#### Impersonation

Once an attacker successfully fixes a session identifier, they can impersonate the victim and gain access to their account without providing valid
credentials. This can result in unauthorized actions, such as modifying personal information, making unauthorized transactions, or even performing
malicious activities on behalf of the victim. An attacker can also manipulate the victim into performing actions they wouldn’t normally do, such
as revealing sensitive information or conducting financial transactions on the attacker’s behalf.

#### Data Breach

If an attacker gains access to a user’s session, they may also gain access to sensitive data associated with that session. This can include
personal information, financial details, or any other confidential data that the user has access to within the application. The compromised data can
be used for identity theft, financial fraud, or other malicious purposes.

#### Privilege Escalation

In some cases, session fixation attacks can be used to escalate privileges within a web application. By fixing a session identifier with higher
privileges, an attacker can bypass access controls and gain administrative or privileged access to the application. This can lead to unauthorized
modifications, data manipulation, or even complete compromise of the application and its underlying systems.

## How To Fix (Passport)

Upon user authentication, it is crucial to regenerate the session identifier to prevent fixation attacks. Passport provides a mechanism to achieve
this by using the `req.session.regenerate()` method. By calling this method after successful authentication, you can ensure that each user
is assigned a new and unique session ID.

#### Noncompliant code example

```

app.post('/login',
  passport.authenticate('local', { failureRedirect: '/login' }),
  function(req, res) {
    // Noncompliant - no session.regenerate after login
    res.redirect('/');
  });

```

#### Compliant solution

```

app.post('/login',
  passport.authenticate('local', { failureRedirect: '/login' }),
  function(req, res) {
    let prevSession = req.session;
    req.session.regenerate((err) => {
      Object.assign(req.session, prevSession);
      res.redirect('/');
    });
  });

```

### How does this work?

The protection works by ensuring that the session identifier, which is used to identify and track a user’s session, is changed or regenerated
during the authentication process.

Here’s how session fixation protection typically works:

1. 
When a user visits a website or logs in, a session is created for them. This session is assigned a unique session identifier, which is stored in a
cookie or passed through URL parameters.

2. 
In a session fixation attack, an attacker tricks a user into using a predetermined session identifier controlled by the attacker. This allows the
attacker to potentially gain unauthorized access to the user’s session.

3. 
To protect against session fixation attacks, session fixation protection mechanisms come into play during the authentication process. When a user
successfully authenticates, this mechanism generates a new session identifier for the user’s session.

4. 
The old session identifier, which may have been manipulated by the attacker, is invalidated and no longer associated with the user’s session.
This ensures that any attempts by the attacker to use the fixed session identifier are rendered ineffective.

5. 
The user is then assigned the new session identifier, which is used for subsequent requests and session tracking. This new session identifier is
typically stored in a new session cookie or passed through URL parameters.

By regenerating the session identifier upon authentication, session fixation protection helps ensure that the user’s session is tied to a
new, secure identifier that the attacker cannot predict or control. This mitigates the risk of an attacker gaining unauthorized access to the
user’s session and helps maintain the integrity and security of the application’s session management process.
