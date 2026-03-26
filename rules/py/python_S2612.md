# File permissions should not be set to world-accessible values

**Key:** `python:S2612`
**Type:** VULNERABILITY
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **SECURITY**: MEDIUM

**Tags:** `cwe`

## Resources

### Documentation

  - OWASP File Permission Testing Guide - [OWASP guidance on testing file permissions in web applications](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/09-Test_File_Permission)

  - Python Documentation - os.umask - [Official Python documentation for the os.umask
  function](https://docs.python.org/3/library/os.html#os.umask)

  - Python Documentation - os.chmod - [Official Python documentation for the os.chmod
  function](https://docs.python.org/3/library/os.html#os.chmod)

  - Python Documentation - os.lchmod - [Official Python documentation for the os.lchmod
  function](https://docs.python.org/3/library/os.html#os.lchmod)

  - Python Documentation - os.fchmod - [Official Python documentation for the os.fchmod
  function](https://docs.python.org/3/library/os.html#os.fchmod)

### Standards

  - CWE - [CWE-266 - Incorrect Privilege Assignment](https://cwe.mitre.org/data/definitions/266)

  - CWE - [CWE-732 - Incorrect Permission Assignment for Critical Resource](https://cwe.mitre.org/data/definitions/732)

  - STIG Viewer - [Application Security and
  Development: V-222430](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222430) - The application must execute without excessive account permissions

  - OWASP - [Top 10 2021 Category A1 - Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/)

  - OWASP - [Top 10 2021 Category A4 - Insecure Design](https://owasp.org/Top10/A04_2021-Insecure_Design/)

  - OWASP - [Top 10 2017 Category A5 - Broken Access Control -
  OWASP Top 10 2017](https://owasp.org/www-project-top-ten/2017/A5_2017-Broken_Access_Control)

## How To Fix

When using `os.umask`, set a restrictive umask value that prevents permissions for "others". The umask value `0o777` ensures
that no permissions are granted to any category by default. This is the most secure approach as it requires explicit permission grants rather than
implicit ones.

#### Noncompliant code example

```

os.umask(0)  # Sensitive

```

#### Compliant solution

```

os.umask(0o777)

```

## Root Cause

In Unix file system permissions, the "`others`" category refers to all users except the owner of the file system resource and the
members of the group assigned to this resource.

Granting permissions to this category can lead to unintended access to files or directories that could allow attackers to obtain sensitive
information, disrupt services or elevate privileges.

### What is the potential impact?

#### Unauthorized access to sensitive information

When file or directory permissions grant access to all users on a system (often represented as "others" or "everyone" in permission models),
attackers who gain access to any user account can read sensitive files containing credentials, configuration data, API keys, database passwords,
personal information, or proprietary business data. This exposure can lead to data breaches, identity theft, compliance violations, and competitive
disadvantage.

#### Service disruption and data corruption

Granting write permissions to broad user categories allows any user on the system to modify or delete critical files and directories. Attackers or
compromised low-privileged accounts can corrupt application data, modify configuration files to alter system behavior or disrupt services, or delete
important resources, leading to service outages, system instability, data loss, and denial of service.

#### Privilege escalation

When executable files or scripts have overly permissive permissions, especially when combined with special permission bits that allow programs to
execute with the permissions of the file owner or group rather than the executing user, attackers can replace legitimate executables with malicious
code. When these modified files are executed by privileged users or processes, the attacker’s code runs with elevated privileges, potentially enabling
them to escalate from a low-privileged account to root or administrator access, install backdoors, or pivot to other systems in the network.
