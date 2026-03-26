# Loop boundaries should not be vulnerable to injection attacks

**Key:** `pythonsecurity:S6680`
**Type:** VULNERABILITY
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonsecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: HIGH

**Tags:** `cwe`

## Introduction

This vulnerability exposes the system to various operational overloads that can lead to either a technical denial of service and/or business
disruptions.

## How To Fix

#### Noncompliant code example

```

def example():
    limit = int(request.args.get('limit'))

    for _ in range(limit):
        # ...

```

#### Compliant solution

```

def example():
    limit = int(request.args.get('limit'))
    restricted_limit = min(10, limit)

    for _ in range(restricted_limit):
        # ...

```

### How does this work?

#### Set limits

Validate loop variable values to ensure they fall within the expected bounds. If a value falls outside of these bounds, reject it as invalid or
adjust it to bring it within bounds. This guarantees that the loop will only iterate over the expected number of elements or perform the expected
number of iterations.

Do not assume that users will provide sensible values. Attackers intentionally choose unusual values to cause the system to misbehave.

## Resources

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-606 - Unchecked Input for Loop Condition](https://cwe.mitre.org/data/definitions/606)

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.

## Root Cause

Loop boundary injections occur in an application when the application retrieves data from a user or a third-party service and inserts it into a
loop or a function acting as a loop, without sanitizing it first.

If an application contains a loop that is vulnerable to injections, it is exposed to attacks that target its availability where that loop is
used.

A user with malicious intent carefully performs actions whose goal is to cause the loop to run for more iterations than the developer intended,
resulting in unexpected behavior or even a crash of the program.

After creating the malicious request, the attacker can attack the servers affected by this vulnerability without relying on any prerequisites.

### What is the potential impact?

After discovering the injection point, attackers insert data into the vulnerable field to either make the affected component inaccessible, attempt
a malfunction, or read from an artifact that exceeds the developer’s intended boundaries.

In languages that don’t enforce memory access checks, this can also lead to a buffer overflow or underflow which may result in sensitive
information disclosure or remote code execution.

Below are some real-world scenarios that illustrate some impacts of an attacker exploiting the vulnerability.

#### Self Denial of service

If the component affected by this vulnerability is not a bottleneck that acts as a single point of failure (SPOF) within the application, the
denial of service might only affect the attacker who initiated it.

Even if the denial of service has little direct impact, it can cause secondary effects in architectures that use containers and container
orchestrators. It could cause unexpected container failures or resource overconsumption, for example.

#### Infrastructure SPOFs

A denial of service attack can be critical to the enterprise if it targets a SPOF component. Sometimes the SPOF is a software architecture
vulnerability (such as a single component on which multiple critical components depend) or an operational vulnerability (for example, insufficient
container creation capabilities or failures from containers to terminate).

In either case, attackers aim to exploit the infrastructure weakness by sending as many malicious payloads as possible, using potentially huge
offensive infrastructures.

These threats are particularly insidious if the attacked organization does not maintain a disaster recovery plan (DRP).
