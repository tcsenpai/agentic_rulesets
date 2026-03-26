# System command arguments constructed from user input should be validated

**Key:** `pythonsecurity:S6350`
**Type:** VULNERABILITY
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonsecurity

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **SECURITY**: MEDIUM

**Tags:** `cwe`

## Resources

### Documentation

  - PHP Supply Chain Attack on Composer - [Analysis of
  CVE-2021-29472](https://blog.sonarsource.com/php-supply-chain-attack-on-composer)

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-88 - Argument Injection or Modification](https://cwe.mitre.org/data/definitions/88)

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.

## How To Fix

Use an allow-list to restrict the arguments to trusted values. This ensures that only pre-approved, safe values can be passed to the system
command. Validate each argument against the allow-list before executing the command.

#### Noncompliant code example

```

import subprocess

@app.route('/example')
def example():
    input = request.args.get("data")
    subprocess.run(["/usr/bin/find", input]) # Noncompliant

```

#### Compliant solution

```

import subprocess

@app.route('/example')
def example():
    ALLOWED = ["file1", "file2", "file3"]
    input = request.args.get("data")
    if input in ALLOWED:
        subprocess.run(["/usr/bin/find", input])

```

## Root Cause

Arguments of system commands are processed by the executed program and are used to configure and influence its behavior. When these arguments are
constructed from user input, attackers can inject malicious arguments that alter the command’s intended behavior.

Control over a single argument might be enough for an attacker to trigger dangerous features. For example, arguments like `-delete` or
`-exec` for the `find` command can completely change what the command does, potentially allowing an attacker to execute
arbitrary commands or overwrite/delete arbitrary files.

### What is the potential impact?

Constructing a single command arguments based on untrusted user inputs might lead to arbitrary command execution depending on the command and the
parameters that controlled by the attacker.

The impact also depends on the access control measures taken on the target system OS. In the worst-case scenario, the process runs with root
privileges, and therefore any OS commands or programs may be affected.

Below are some real-world scenarios that illustrate some impacts of an attacker exploiting the vulnerability.

#### Denial of service and data leaks

In this scenario, the attack aims to disrupt the organization’s activities and profit from data leaks.

An attacker could, for example:

  - download the internal server’s data, most likely to sell it

  - modify data, send malware

  - stop services or exhaust resources (with fork bombs for example)

This threat is particularly insidious if the attacked organization does not maintain a disaster recovery plan (DRP).

#### Root privilege escalation and pivot

In this scenario, the attacker can do everything described in the previous section. The difference is that the attacker also manages to elevate
their privileges to an administrative level and attacks other servers.

Here, the impact depends on how much the target company focuses on its Defense In Depth. For example, the entire infrastructure can be compromised
by a combination of OS injections and **misconfiguration** of:

  - Docker or Kubernetes clusters

  - cloud services

  - network firewalls and routing

  - OS access control
