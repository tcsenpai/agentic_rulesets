# Dynamically executing code is security-sensitive

**Key:** `python:S1523`
**Type:** SECURITY_HOTSPOT
**Severity:** CRITICAL
**Status:** DEPRECATED
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Tags:** `deprecated`

## How To Fix

## Recommended Secure Coding Practices

Regarding the execution of unknown code, the best solution is to not run code provided by an untrusted source. If you really need to do it, run the
code in a [sandboxed](https://en.wikipedia.org/wiki/Sandbox_(computer_security)) environment. Use jails, firewalls and whatever means your
operating system and programming language provide (example: [Security Managers](https://wiki.sei.cmu.edu/confluence/display/java/SEC54-J.+Create+a+secure+sandbox+using+a+security+manager) in java, [iframes](https://www.w3schools.com/tags/att_iframe_sandbox.asp) and [same-origin
policy](https://en.wikipedia.org/wiki/Same-origin_policy) for javascript in a web browser).

Do not try to create a blacklist of dangerous code. It is impossible to cover all attacks that way.

Avoid using dynamic code APIs whenever possible. Hard-coded code is always safer.

## Sensitive Code Example

```

import os

value = input()
command = 'os.system("%s")' % value

def evaluate(command, file, mode):
    eval(command)  # Sensitive.

eval(command)  # Sensitive. Dynamic code

def execute(code, file, mode):
    exec(code)  # Sensitive.
    exec(compile(code, file, mode))  # Sensitive.

exec(command)  # Sensitive.

```

## See

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-95 - Improper Neutralization of Directives in Dynamically Evaluated Code ('Eval
  Injection')](https://cwe.mitre.org/data/definitions/95)

## Root Cause

This rule is deprecated, and will eventually be removed.

Executing code dynamically is security-sensitive. It has led in the past to the following vulnerabilities:

  - [CVE-2017-9807](https://www.cve.org/CVERecord?id=CVE-2017-9807)

  - [CVE-2017-9802](https://www.cve.org/CVERecord?id=CVE-2017-9802)

Some APIs enable the execution of dynamic code by providing it as strings at runtime. These APIs might be useful in some very specific
meta-programming use-cases. However most of the time their use is frowned upon because they also increase the risk of maliciously [Injected Code](https://owasp.org/www-community/attacks/Code_Injection). Such attacks can either run on the server or in the client (example:
XSS attack) and have a huge impact on an application’s security.

This rule marks for review each occurrence of such dynamic code execution. This rule does not detect code injections. It only highlights the use of
APIs which should be used sparingly and very carefully.

## Assess The Problem

## Ask Yourself Whether

  - the executed code may come from an untrusted source and hasn’t been sanitized.

  - you really need to run code dynamically.

There is a risk if you answered yes to any of those questions.
