# Accessing files should not lead to filesystem oracle attacks

**Key:** `pythonsecurity:S6549`
**Type:** VULNERABILITY
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonsecurity

**Clean Code Attribute:** TRUSTWORTHY (RESPONSIBLE)

## Impacts

- **SECURITY**: MEDIUM

**Tags:** `cwe`

## How To Fix (Python Standard Library)

The following code is vulnerable to a file system oracle as it allows testing the existence of a file anywhere on the file system.

#### Noncompliant code example

```

from pathlib import Path
from flask import Flask, request

app = Flask('example')
TARGET_DIRECTORY = Path("/path/to/target/directory/")

@app.route('/example')
def example():
    filename = request.args.get("filename")
    file_path = Path(TARGET_DIRECTORY, filename)
    if not file_path.exists():  # Noncompliant
        raise IOError("File does not exist in the target directory")

```

#### Compliant solution

```

from pathlib import Path
from flask import Flask, request

app = Flask('example')
TARGET_DIRECTORY = Path("/path/to/target/directory/")

@app.route('/example')
def example():
    filename = request.args.get("filename")
    file_path = Path(TARGET_DIRECTORY, filename)
    canonical_path = file_path.resolve()
    try:
        canonical_path.relative_to(TARGET_DIRECTORY.resolve())
    except ValueError:
        raise IOError("Entry is outside of the target directory")
    if not canonical_path.exists():
        raise IOError("File does not exist in the target directory")

```

### How does this work?

#### Canonical path validation

The universal way to avoid filesystem oracle vulnerabilities is to validate paths constructed from untrusted data:

  1. Ensure the target directory path ends with a forward slash to prevent partial path traversal (see the "Pitfalls" section).

  2. Resolve the canonical path of the file by using methods like `pathlib.Path.resolve`. This will resolve relative paths or path
  components like `../` and remove any ambiguity regarding the file’s location.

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

For example, the following code is vulnerable to partial path injection. Note that the string `target_directory` does not end with a
path separator:

```

import os

target_directory = "/Users/John"

def endpoint(filename: str):
    file_path = os.path.join(target_directory, filename)
    canonical_path = os.path.abspath(file_path)

    if not canonical_path.startswith(target_directory):
        raise IOError("Entry is outside of the target directory")

```

This check can be bypassed if other directories start with `John`. For instance, `"/Users/Johnny".startswith("/Users/John")`
returns `True`. Thus, for validation, `"/Users/John"` should actually be `"/Users/John/"`.

#### Do not use pathlib.Path.joinpath or the `/` operator as a validator

As specified in the [official documentation](https://docs.python.org/3/library/pathlib.html#pathlib.PurePath.joinpath), if the given
parameter is an absolute path, the base object from which the method is called is discarded and is not included in the resulting string.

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
