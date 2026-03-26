# Configuring loggers is security-sensitive

**Key:** `python:S4792`
**Type:** SECURITY_HOTSPOT
**Severity:** CRITICAL
**Status:** DEPRECATED
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Tags:** `deprecated`

## Root Cause

This rule is deprecated, and will eventually be removed.

Configuring loggers is security-sensitive. It has led in the past to the following vulnerabilities:

  - [CVE-2018-0285](https://www.cve.org/CVERecord?id=CVE-2018-0285)

  - [CVE-2000-1127](https://www.cve.org/CVERecord?id=CVE-2000-1127)

  - [CVE-2017-15113](https://www.cve.org/CVERecord?id=CVE-2017-15113)

  - [CVE-2015-5742](https://www.cve.org/CVERecord?id=CVE-2015-5742)

Logs are useful before, during and after a security incident.

  - Attackers will most of the time start their nefarious work by probing the system for vulnerabilities. Monitoring this activity and stopping it
  is the first step to prevent an attack from ever happening.

  - In case of a successful attack, logs should contain enough information to understand what damage an attacker may have inflicted.

Logs are also a target for attackers because they might contain sensitive information. Configuring loggers has an impact on the type of information
logged and how they are logged.

This rule flags for review code that initiates loggers configuration. The goal is to guide security code reviews.

## Assess The Problem

## Ask Yourself Whether

  - unauthorized users might have access to the logs, either because they are stored in an insecure location or because the application gives access
  to them.

  - the logs contain sensitive information on a production server. This can happen when the logger is in debug mode.

  - the log can grow without limit. This can happen when additional information is written into logs every time a user performs an action and the
  user can perform the action as many times as he/she wants.

  - the logs do not contain enough information to understand the damage an attacker might have inflicted. The loggers mode (info, warn, error) might
  filter out important information. They might not print contextual information like the precise time of events or the server hostname.

  - the logs are only stored locally instead of being backuped or replicated.

There is a risk if you answered yes to any of those questions.

## How To Fix

## Recommended Secure Coding Practices

  - Check that your production deployment doesn’t have its loggers in "debug" mode as it might write sensitive information in logs.

  - Production logs should be stored in a secure location which is only accessible to system administrators.

  - Configure the loggers to display all warnings, info and error messages. Write relevant information such as the precise time of events and the
  hostname.

  - Choose log format which is easy to parse and process automatically. It is important to process logs rapidly in case of an attack so that the
  impact is known and limited.

  - Check that the permissions of the log files are correct. If you index the logs in some other service, make sure that the transfer and the
  service are secure too.

  - Add limits to the size of the logs and make sure that no user can fill the disk with logs. This can happen even when the user does not control
  the logged information. An attacker could just repeat a logged action many times.

Remember that configuring loggers properly doesn’t make them bullet-proof. Here is a list of recommendations explaining on how to use your
logs:

  - Don’t log any sensitive information. This obviously includes passwords and credit card numbers but also any personal information such as user
  names, locations, etc…​ Usually any information which is protected by law is good candidate for removal.

  - Sanitize all user inputs before writing them in the logs. This includes checking its size, content, encoding, syntax, etc…​ As for any user
  input, validate using whitelists whenever possible. Enabling users to write what they want in your logs can have many impacts. It could for example
  use all your storage space or compromise your log indexing service.

  - Log enough information to monitor suspicious activities and evaluate the impact an attacker might have on your systems. Register events such as
  failed logins, successful logins, server side input validation failures, access denials and any important transaction.

  - Monitor the logs for any suspicious activity.

## Sensitive Code Example

```

import logging
from logging import Logger, Handler, Filter
from logging.config import fileConfig, dictConfig

logging.basicConfig()  # Sensitive

logging.disable()  # Sensitive

def update_logging(logger_class):
    logging.setLoggerClass(logger_class)  # Sensitive

def set_last_resort(last_resort):
    logging.lastResort = last_resort  # Sensitive

class CustomLogger(Logger):  # Sensitive
    pass

class CustomHandler(Handler):  # Sensitive
    pass

class CustomFilter(Filter):  # Sensitive
    pass

def update_config(path, config):
    fileConfig(path)  # Sensitive
    dictConfig(config)  # Sensitive

```

## See

  - OWASP - [Top 10 2021 Category A9 - Security Logging and
  Monitoring Failures](https://owasp.org/Top10/A09_2021-Security_Logging_and_Monitoring_Failures/)

  - OWASP - [Top 10 2017 Category A3 - Sensitive Data
  Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

  - OWASP - [Top 10 2017 Category A10 -
  Insufficient Logging & Monitoring](https://owasp.org/www-project-top-ten/2017/A10_2017-Insufficient_Logging%2526Monitoring)

  - CWE - [CWE-117 - Improper Output Neutralization for Logs](https://cwe.mitre.org/data/definitions/117)

  - CWE - [CWE-532 - Information Exposure Through Log Files](https://cwe.mitre.org/data/definitions/532)
