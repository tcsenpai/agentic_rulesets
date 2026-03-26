# Using command line arguments is security-sensitive

**Key:** `python:S4823`
**Type:** SECURITY_HOTSPOT
**Severity:** CRITICAL
**Status:** DEPRECATED
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Tags:** `deprecated`

## Root Cause

This rule is deprecated, and will eventually be removed.

Using command line arguments is security-sensitive. It has led in the past to the following vulnerabilities:

  - [CVE-2018-7281](https://www.cve.org/CVERecord?id=CVE-2018-7281)

  - [CVE-2018-12326](https://www.cve.org/CVERecord?id=CVE-2018-12326)

  - [CVE-2011-3198](https://www.cve.org/CVERecord?id=CVE-2011-3198)

Command line arguments can be dangerous just like any other user input. They should never be used without being first validated and sanitized.

Remember also that any user can retrieve the list of processes running on a system, which makes the arguments provided to them visible. Thus
passing sensitive information via command line arguments should be considered as insecure.

This rule raises an issue on every reference to `sys.argv`, call to `optparse.OptionParser()` or a call to
`argparse.ArgumentParser()`. The goal is to guide security code reviews.

## Assess The Problem

## Ask Yourself Whether

  - any of the command line arguments are used without being sanitized first.

  - your application accepts sensitive information via command line arguments.

If you answered yes to any of these questions you are at risk.

## How To Fix

## Recommended Secure Coding Practices

[Sanitize](https://www.owasp.org/index.php/Input_Validation_Cheat_Sheet) all command line arguments before using them.

Any user or application can list running processes and see the command line arguments they were started with. There are safer ways of providing
sensitive information to an application than exposing them in the command line. It is common to write them on the process' standard input, or give the
path to a file containing the information.

## See

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-88 - Argument Injection or Modification](https://cwe.mitre.org/data/definitions/88)

  - CWE - [CWE-214 - Information Exposure Through Process Environment](https://cwe.mitre.org/data/definitions/214)
