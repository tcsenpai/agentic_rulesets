# Memory allocations should not be vulnerable to Denial of Service attacks

**Key:** `pythonsecurity:S6639`
**Type:** VULNERABILITY
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonsecurity

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **SECURITY**: MEDIUM

**Tags:** `cwe`

## How To Fix

#### Noncompliant code example

```

def example():
    limit = int(request.args.get('limit'))

    data = '#' * limit  # Noncompliant

```

#### Compliant solution

```

def example():
    limit = int(request.args.get('limit'))
    restricted_limit = min(10, limit)

    data = '#' * restricted_limit

```

### How does this work?

#### Enforce an upper limit

When performing a memory allocation whose size depends on a user-controlled parameter, it is of prime importance to enforce an upper limit to the
size being allocated. This will prevent any overly big memory slot from being consumed by a single allocation.

Note that forcing an upper limit will not prevent Denial of Service attacks. When an allocation size is restricted to a reasonable amount,
attackers can still request the allocating feature multiple times until the combined allocation size becomes big enough to cause exhaustion. However,
the smaller the allowed allocation size, the higher the number of necessary requests and, thus, the higher the required resources on the attacker
side. As for most of the DoS attack vectors, a trade-off must be found to prevent most attackers from causing exhaustion while keeping a good level of
performance and usability.

Here, the example compliant code uses the `min` function to enforce a reasonable upper bound to the allocation size. In that case, no
more than 10 bytes can be allocated at a time.

#### Harden the execution environment configuration

As a defense in depth measure, it is advised to harden the execution environment configuration regarding memory usage. This can effectively reduce
the scope of a successful Denial of Service attack and prevent a complete outage, potentially ranging over multiple applications.

When running the application in a contained environment, like a Docker container, it is usually possible to limit the amount of memory provided to
the contained environment. In that case, memory exhaustion will only impact the application hosting container and not the host system.

When running the application directly on a physical or heavy virtualized server, memory limits can sometimes be set on the application’s associated
service account. For example, the `ulimit` mechanism of Unix based operating systems can be used for that purpose. With such a limit set
up, memory exhaustion only impacts the applications and processes owned by the related service account.

## Root Cause

By repeatedly requesting a feature that consumes a lot of memory, attackers can constantly occupy an important part of an application’s hosting
server memory. Depending on the application’s deployment architecture, hosting server resources and attackers' capabilities, this can lead to an
exhaustion of the available server’s memory.

### What is the potential impact?

A server that faces a memory exhaustion situation can become unstable. The exact impact will depend on how the affected application is deployed and
how well the hosting server configuration is hardened.

In the worst case, when the application is deployed in an uncontained environment, directly on its host system, the memory exhaustion will affect
the whole hosting server. The server’s operating system might start killing arbitrary memory-intensive processes, including the main application or
other sensitive ones. This will result in a general operating failure, also known as a Denial of Service (DoS).

In cases where the application is deployed in a virtualized or otherwise contained environment, or where memory usage limits are in place, the
consequences are limited to the vulnerable application only. In that case, other processes and applications hosted on the same server may keep on
running without perturbation. The mainly affected application will still stop working properly.

In general, that kind of DoS attack can have severe financial consequences. They are particularly important when the affected systems are
business-critical.

## Resources

### Documentation

  - [OWASP](https://owasp.org/www-community/attacks/Denial_of_Service) - Denial of Service

  - [archlinux.org](https://man.archlinux.org/man/core/pam/pam_limits.8.en) - pam_limits - PAM module to limit resources

  - [RedHat](https://access.redhat.com/solutions/1257953) - How to set limits for services in RHEL and systemd

### Standards

  - OWASP - [Top 10 2021 Category A3 - Injection](https://owasp.org/Top10/A03_2021-Injection/)

  - OWASP - [Top 10 2017 Category A1 - Injection](https://owasp.org/www-project-top-ten/2017/A1_2017-Injection)

  - CWE - [CWE-789 - Memory Allocation with Excessive Size Value](https://cwe.mitre.org/data/definitions/789)

  - STIG Viewer - [Application Security and
  Development: V-222594](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222594) - The application must restrict the ability to launch Denial of Service (DoS) attacks against itself or other information
  systems.

  - STIG Viewer - [Application Security and
  Development: V-222667](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222667) - Protections against DoS attacks must be implemented.

  - STIG Viewer - [Application Security and
  Development: V-222609](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222609) - The application must not be subject to input handling vulnerabilities.

## Introduction

Memory allocation injections occur when an application computes the size of a piece of memory to be allocated from an untrusted source. In such a
case, an attacker could be able to make the application unwillingly consume an important amount of memory by enforcing a large allocation size.
