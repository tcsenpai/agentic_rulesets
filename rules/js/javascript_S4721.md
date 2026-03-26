# Using shell interpreter when executing OS commands is security-sensitive

**Key:** `javascript:S4721`
**Type:** SECURITY_HOTSPOT
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Tags:** `cwe`

## Assess The Problem

## Ask Yourself Whether

- 
OS command name or parameters are user-controlled.

There is a risk if you answered yes to this question.

## Root Cause

Arbitrary OS command injection vulnerabilities are more likely when a shell is spawned rather than a new process, indeed shell meta-chars can be
used (when parameters are user-controlled for instance) to inject OS commands.

## How To Fix

## Recommended Secure Coding Practices

Use functions that don’t spawn a shell.

## Sensitive Code Example

```

const cp = require('child_process');

// A shell will be spawn in these following cases:
cp.exec(cmd); // Sensitive
cp.execSync(cmd); // Sensitive

cp.spawn(cmd, { shell: true }); // Sensitive
cp.spawnSync(cmd, { shell: true }); // Sensitive
cp.execFile(cmd, { shell: true }); // Sensitive
cp.execFileSync(cmd, { shell: true }); // Sensitive

```

## Compliant Solution

```

const cp = require('child_process');

cp.spawnSync("/usr/bin/file.exe", { shell: false }); // Compliant

```

## See

- 
OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

- 
OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

- 
CWE - [CWE-78 - Improper Neutralization of Special Elements used in an OS Command](https://cwe.mitre.org/data/definitions/78)
