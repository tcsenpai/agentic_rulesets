# Server hostnames should be verified during SSL/TLS connections

**Key:** `typescript:S5527`
**Type:** VULNERABILITY
**Severity:** CRITICAL
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: HIGH

**Tags:** `cwe`, `privacy`, `ssl`

## Introduction

This vulnerability allows attackers to impersonate a trusted host.

## Resources

### Standards

- 
OWASP - [Top 10 2021 Category A2 - Cryptographic Failures](https://owasp.org/Top10/A02_2021-Cryptographic_Failures/)

- 
OWASP - [Top 10 2021 Category A5 - Security Misconfiguration](https://owasp.org/Top10/A05_2021-Security_Misconfiguration/)

- 
OWASP - [Top 10 2021 Category A7 - Identification and
Authentication Failures](https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/)

- 
OWASP - [Top 10 2017 Category A3 - Sensitive Data Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

- 
OWASP - [Top 10 2017 Category A6 - Security Misconfiguration](https://owasp.org/www-project-top-ten/2017/A6_2017-Security_Misconfiguration)

- 
CWE - [CWE-297 - Improper Validation of Certificate with Host Mismatch](https://cwe.mitre.org/data/definitions/297)

- 
STIG Viewer - [Application Security and
Development: V-222550](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222550) - The application must validate certificates by constructing a certification path to an accepted trust anchor.

## How To Fix (Node.js)

The following code contains examples of disabled hostname validation.

The hostname validation gets disabled by overriding `checkServerIdentity`
with an empty implementation. It is highly recommended to use the original
implementation.

#### Noncompliant code example

```

const https = require('node:https');

let options = {
  hostname: 'www.example.com',
  port: 443,
  path: '/',
  method: 'GET',
  checkServerIdentity: function() {}, // Noncompliant
  secureProtocol: 'TLSv1_2_method'
};

let req = https.request(options, (res) => {
  res.on('data', (d) => {
    process.stdout.write(d);
  });
});

```

```

const tls = require('node:tls');

let options = {
  checkServerIdentity: function() {}, // Noncompliant
  secureProtocol: 'TLSv1_2_method'
};

let socket = tls.connect(443, "www.example.com", options, () => {
  process.stdin.pipe(socket);
  process.stdin.resume();
});

```

#### Compliant solution

```

const https = require('node:https');

let options = {
  hostname: 'www.example.com',
  port: 443,
  path: '/',
  method: 'GET',
  secureProtocol: 'TLSv1_2_method'
};

let req = https.request(options, (res) => {
  res.on('data', (d) => {
    process.stdout.write(d);
  });
});

```

```

const tls = require('node:tls');

let options = {
  secureProtocol: 'TLSv1_2_method'
};

let socket = tls.connect(443, "www.example.com", options, () => {
  process.stdin.pipe(socket);
  process.stdin.resume();
});

```

### How does this work?

To fix the vulnerability of disabled hostname validation, it is strongly
recommended to first re-enable the default validation and fix the root cause: the validity of the certificate.

#### Use valid certificates

If a hostname validation failure prevents connecting to the target server, keep
in mind that **one system’s code should not work around another system’s problems**,
as this creates unnecessary dependencies and can lead to reliability issues.

Therefore, the first solution is to change the remote host’s certificate to
match its identity. If the remote host is not under your control, consider replicating its
service to a server whose certificate you can change yourself.

In case the contacted host is located on a development machine, and if there
is no other choice, try following this solution:

- 
Create a self-signed certificate for that machine.

- 
Add this self-signed certificate to the system’s trust store.

- 
If the hostname is not `localhost`, add the hostname in the `/etc/hosts` file.

## Root Cause

Transport Layer Security (TLS) provides secure communication between systems
over the internet by encrypting the data sent between them. In this process,
the role of hostname validation, combined with certificate validation, is to
ensure that a system is indeed the one it claims to be, adding an extra layer
of trust and security.

When hostname validation is disabled, the client skips this critical check.
This creates an opportunity for attackers to pose as a trusted entity and
intercept, manipulate, or steal the data being transmitted.

To do so, an attacker would obtain a valid certificate
authenticating `example.com`, serve it using a different hostname, and
the application code would still accept it.

### What is the potential impact?

Establishing trust in a secure way is a non-trivial task. When you disable
hostname validation, you are removing a key mechanism designed to build this
trust in internet communication, opening your system up to a number of
potential threats.

#### Identity spoofing

If a system does not validate hostnames, it cannot confirm the identity of
the other party involved in the communication. An attacker can exploit this by
creating a fake server and masquerading it as a legitimate one. For example,
they might set up a server that looks like your bank’s server, tricking your
system into thinking it is communicating with the bank. This scenario, called
identity spoofing, allows the attacker to collect any data your system sends
to them, potentially leading to significant data breaches.
