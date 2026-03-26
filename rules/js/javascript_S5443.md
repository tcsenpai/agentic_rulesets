# Using publicly writable directories is security-sensitive

**Key:** `javascript:S5443`
**Type:** SECURITY_HOTSPOT
**Severity:** CRITICAL
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Tags:** `cwe`

## How To Fix

## Recommended Secure Coding Practices

- 
Use a dedicated sub-folder with tightly controlled permissions

- 
Use secure-by-design APIs to create temporary files. Such API will make sure:

  - 
The generated filename is unpredictable

  - 
The file is readable and writable only by the creating user ID

  - 
The file descriptor is not inherited by child processes

  - 
The file will be destroyed as soon as it is closed

## Sensitive Code Example

```

const fs = require('fs');

let tmp_file = "/tmp/temporary_file"; // Sensitive
fs.readFile(tmp_file, 'utf8', function (err, data) {
  // ...
});

```

```

const fs = require('fs');

let tmp_dir = process.env.TMPDIR; // Sensitive
fs.readFile(tmp_dir + "/temporary_file", 'utf8', function (err, data) {
  // ...
});

```

## Compliant Solution

```

const tmp = require('tmp');

const tmpobj = tmp.fileSync(); // Compliant

```

## See

- 
OWASP - [Top 10 2021 Category A1 - Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/)

- 
OWASP - [Top 10 2017 Category A5 - Broken Access Control](https://owasp.org/www-project-top-ten/2017/A5_2017-Broken_Access_Control)

- 
OWASP - [Top 10 2017 Category A3 - Sensitive Data Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

- 
CWE - [CWE-377 - Insecure Temporary File](https://cwe.mitre.org/data/definitions/377)

- 
CWE - [CWE-379 - Creation of Temporary File in Directory with Incorrect Permissions](https://cwe.mitre.org/data/definitions/379)

- 
[OWASP, Insecure Temporary File](https://owasp.org/www-community/vulnerabilities/Insecure_Temporary_File)

- 
STIG Viewer - [Application Security and
Development: V-222567](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222567) - The application must not be vulnerable to race conditions.

## Assess The Problem

## Ask Yourself Whether

- 
Files are read from or written into a publicly writable folder

- 
The application creates files with predictable names into a publicly writable folder

There is a risk if you answered yes to any of those questions.

## Root Cause

Operating systems have global directories where any user has write access. Those folders are mostly used as temporary storage areas like
`/tmp` in Linux based systems. An application  manipulating files from these folders is exposed to race conditions on filenames: a
malicious user can try to create a file with a predictable name before the application does. A successful attack can result in other files being
accessed, modified, corrupted or deleted. This risk is even higher if the application runs with elevated permissions.

In the past, it has led to the following vulnerabilities:

- 
[CVE-2012-2451](https://nvd.nist.gov/vuln/detail/CVE-2012-2451)

- 
[CVE-2015-1838](https://nvd.nist.gov/vuln/detail/CVE-2015-1838)

This rule raises an issue whenever it detects a hard-coded path to a publicly writable directory like `/tmp` (see examples below). It
also detects access to environment variables that point to publicly writable directories, e.g., `TMP` and `TMPDIR`.

- 
`/tmp`

- 
`/var/tmp`

- 
`/usr/tmp`

- 
`/dev/shm`

- 
`/dev/mqueue`

- 
`/run/lock`

- 
`/var/run/lock`

- 
`/Library/Caches`

- 
`/Users/Shared`

- 
`/private/tmp`

- 
`/private/var/tmp`

- 
`\Windows\Temp`

- 
`\Temp`

- 
`\TMP`
