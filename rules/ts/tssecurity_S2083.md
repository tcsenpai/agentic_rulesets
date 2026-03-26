# I/O function calls should not be vulnerable to path injection attacks

**Key:** `tssecurity:S2083`
**Type:** VULNERABILITY
**Severity:** BLOCKER
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** tssecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: BLOCKER

**Tags:** `cwe`

## How To Fix (Express.js)

The following code is vulnerable to path injection as it creates a path using untrusted data without validation.

In this particular case, the code can be exploited with the following input to read arbitrary files outside of the intended directory:

```

../../../../

```

#### Noncompliant code example

```

const path = require('path');

function (req, res) {
  const targetDirectory = "/data/app/resources/";
  const userFilename = path.join(targetDirectory, req.query.filename);

  res.sendFile(userFilename); // Noncompliant
}

```

#### Compliant solution

```

const path = require('path');

function (req, res) {
  const targetDirectory = "/data/app/resources/";
  const userFilename = req.query.filename;

  res.sendFile(userFilename, { root: targetDirectory });
}

```

### How does this work?

#### Use secure-by-design APIs

Some libraries contain APIs with these three capabilities:

  - File retrieval in a file system.

  - Restriction of the file retrieval to a specific folder (thus sanitizing and validating untrusted data).

  - A feature, such as a file download or file deletion.

They can be referred to as "secure-by-design" APIs. Using this type of API, such as 'res.sendFile() (used with options.root)', brings multiple
layers of security to the code while keeping the code base shorter.

Behind the scenes, this function protects against both regular and partial path injection.

#### Canonical path validation

If it is impossible to use secure-by-design APIs that do this automatically, the universal way to prevent path injection is to validate paths
constructed from untrusted data:

  1. Ensure the target directory path ends with a forward slash to prevent partial path traversal, for example, `/base/dirmalicious`
  starts with `/base/dir` but does not start with `/base/dir/`.

  2. Resolve the canonical path of the file by using methods like ``fs.realPath``. This will resolve relative path or path components like
  `../` and removes any ambiguity regarding the file’s location.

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

#### Do not use path.resolve as a validator

The [official documentation](https://nodejs.org/api/path.html#pathresolvepaths) states that if any argument other than the first is an
absolute path, any previous argument is discarded.

This means that including untrusted data in any of the parameters and using the resulting string for file operations may lead to a path traversal
vulnerability.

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

## Root Cause

Path injections occur when an application uses untrusted data to construct a file path and access this file without validating its path first.

A user with malicious intent would inject specially crafted values, such as `../`, to change the initial intended path. The resulting
path would resolve somewhere in the filesystem where the user should not normally have access to.

### What is the potential impact?

A web application is vulnerable to path injection and an attacker is able to exploit it.

The files that can be affected are limited by the permission of the process that runs the application. Worst case scenario: the process runs with
root privileges on Linux, and therefore any file can be affected.

Below are some real-world scenarios that illustrate some impacts of an attacker exploiting the vulnerability.

#### Override or delete arbitrary files

The injected path component tampers with the location of a file the application is supposed to delete or write into. The vulnerability is exploited
to remove or corrupt files that are critical for the application or for the system to work properly.

It could result in data being lost or the application being unavailable.

#### Read arbitrary files

The injected path component tampers with the location of a file the application is supposed to read and output. The vulnerability is exploited to
leak the content of arbitrary files from the file system, including sensitive files like SSH private keys.

## How To Fix (Node.js)

The following code is vulnerable to path injection as it creates a path using untrusted data without validation.

In this particular case, the code can be exploited with the following input to read arbitrary files outside of the intended directory:

```

../../../../

```

#### Noncompliant code example

```

const path = require('path');
const fs   = require('fs');

function (req, res) {
  const targetDirectory = "/data/app/resources/";
  const userFilename = path.join(targetDirectory, req.query.filename);

  let data = fs.readFileSync(userFilename, { encoding: 'utf8', flag: 'r' }); // Noncompliant
}

```

#### Compliant solution

```

const path = require('path');
const fs   = require('fs');

function (req, res) {
  const targetDirectory = "/data/app/resources/";
  const userFilename = path.join(targetDirectory, req.query.filename);
  const userFilenameCanonical = fs.realPath(userFilename);

  if (!userFilenameCanonical.startsWith(targetDirectory)) {
    res.status(401).send();
  }

  let data = fs.readFileSync(userFilenameCanonical, { encoding: 'utf8', flag: 'r' });
}

```

### How does this work?

#### Canonical path validation

If it is impossible to use secure-by-design APIs that do this automatically, the universal way to prevent path injection is to validate paths
constructed from untrusted data:

  1. Ensure the target directory path ends with a forward slash to prevent partial path traversal, for example, `/base/dirmalicious`
  starts with `/base/dir` but does not start with `/base/dir/`.

  2. Resolve the canonical path of the file by using methods like ``fs.realPath``. This will resolve relative path or path components like
  `../` and removes any ambiguity regarding the file’s location.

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

const path = require('path');

function (req, res) {
  const targetDirectory = "/data/app/resources"
  const userFilename = path.join(targetDirectory, req.query.filename));
  const userFilename = fs.realPath(userFilename);

  if (!userFilename.startsWith(targetDirectory)) {
    res.status(401).send();
  }

  let data = fs.readFileSync(userFilename);
}

```

This check can be bypassed because `"/Users/Johnny".startsWith("/Users/John")` returns `true`. Thus, for validation,
`"/Users/John"` should actually be `"/Users/John/"`.

**Warning**: Some functions remove the terminating path separator in their return value.
  

  The validation code should be tested to ensure that it cannot be impacted by this issue.

#### Do not use path.resolve as a validator

The [official documentation](https://nodejs.org/api/path.html#pathresolvepaths) states that if any argument other than the first is an
absolute path, any previous argument is discarded.

This means that including untrusted data in any of the parameters and using the resulting string for file operations may lead to a path traversal
vulnerability.
