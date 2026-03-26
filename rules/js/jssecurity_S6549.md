# Accessing files should not lead to filesystem oracle attacks

**Key:** `jssecurity:S6549`
**Type:** VULNERABILITY
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** ALL
**Repository:** jssecurity

**Clean Code Attribute:** TRUSTWORTHY (RESPONSIBLE)

## Impacts

- **SECURITY**: MEDIUM

**Tags:** `cwe`

## How To Fix (Node.js)

The following code is vulnerable to a file system oracle as it allows testing the existence of a file anywhere on the file system.

#### Noncompliant code example

```

const fs = require('fs');
const express = require('express');

const app = express();
const targetDirectory = '/path/to/target/directory/';

app.get('/file-exists', (req, res) => {
    const filename = req.query.filename;
    const filePath = targetDirectory + filename;

    if (!fs.existsSync(filePath)) { // Noncompliant
        return res.status(404).json({ message: 'File not found' });
    }
    return res.status(200).json({ message: 'File found' });
});

```

#### Compliant solution

```

const fs = require('fs');
const path = require('path');
const express = require('express');

const app = express();
const targetDirectory = '/path/to/target/directory/';

app.get('/file-exists', (req, res) => {
    const filename = req.query.filename;
    const filePath = path.join(targetDirectory, filename);
    const canonicalPath = path.resolve(filePath);

    if (!canonicalPath.startsWith(path.resolve(targetDirectory))) {
        return res.status(404).json({ message: 'Entry is outside of the target directory' });
    } else if (!fs.existsSync(canonicalPath)) {
        return res.status(404).json({ message: 'File not found' });
    }
    return res.status(200).json({ message: 'File found' });
});

```

### How does this work?

#### Canonical path validation

The universal way to avoid filesystem oracle vulnerabilities is to validate paths constructed from untrusted data:

  1. Ensure the target directory path ends with a forward slash to prevent partial path traversal (see the "Pitfalls" section).

  2. Resolve the canonical path of the file by using methods like `path.resolve`. This will resolve relative paths or path components like
  `../` and remove any ambiguity regarding the file’s location.

  3. Check that the canonical path is within the directory where the file should be located.

**Important Note**: The order of this process pattern is important. The code must follow this order exactly to be secure by
design:

  1. `data = transform(user_input);`

  2. `data = normalize(data);`

  3. `data = sanitize(data);`

  4. `use(data);`

As pointed out in [this SonarSource talk](https://www.youtube.com/watch?v=V-DdcKADnFk), failure to follow this exact order leads to
security vulnerabilities.

### Pitfalls

#### Partial Path Traversal

When validating untrusted paths by checking if they start with a trusted folder name, **ensure the validation string contains a path
separator as the last character**.
  

  A partial path traversal vulnerability can be unintentionally introduced into the application without a path separator as the last character of the
  validation strings.

For example, the following code is vulnerable to partial path injection. Note that the string `targetDirectory` does not end with a path
separator:

```

const fs = require('fs');
const path = require('path');

const targetDirectory = '/Users/John';

app.get('/endpoint', (req, res) => {
    const filename = req.query.filename;
    const filePath = path.join(targetDirectory, filename);
    const canonicalPath = path.resolve(filePath);

    if (!canonicalPath.startsWith(targetDirectory)) {
        return res.status(404).json({ message: 'Entry is outside of the target directory' });
    }
});

```

This check can be bypassed if other directories start with `John`. For instance, `"/Users/Johnny".startsWith("/Users/John")`
returns `true`. Thus, for validation, `"/Users/John"` should actually be `"/Users/John/"`.

#### Do not use path.join as a validator

As specified in the [official documentation](https://nodejs.org/api/path.html#path_path_join_paths), if the given parameter is an
absolute path, the base object from which the method is called is discarded and is not included in the resulting string.

This means that including untrusted data in the parameter and using the resulting string for file operations may lead to a path traversal
vulnerability.

## Root Cause

Applications behave as filesystem oracles when they disclose to attackers if resources from the filesystem exist or not.

A user with malicious intent would inject specially crafted values, such as `../`, to change the initially intended path. The resulting
path would resolve to a location somewhere in the filesystem which the user should not normally have access to.

### What is the potential impact?

An attacker exploiting a filesystem oracle vulnerability can determine if a file exists or not.

The files that can be affected are limited by the permission of the process that runs the application. Worst case scenario: the process runs with
elevated privileges, and therefore any file can be affected.

Below are some real-world scenarios that illustrate some impacts of an attacker exploiting the vulnerability.

#### Information gathering

The vulnerability is exploited to gather information about the host system. The filesystem oracle can help identify user accounts, running
services, or the exact version of installed software.

## Resources

### Standards

  - OWASP - [Top 10 2021 Category A1 - Broken Access Control](https://owasp.org/Top10/A01_2021-Broken_Access_Control/)

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - OWASP - [Top 10 2017 Category A5 - Broken Access
  Control](https://owasp.org/www-project-top-ten/2017/A5_2017-Broken_Access_Control)

  - CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

  - CWE - [CWE-22 - Improper Limitation of a Pathname to a Restricted Directory ('Path
  Traversal')](https://cwe.mitre.org/data/definitions/22)

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.
