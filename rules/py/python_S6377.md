# XML signatures should be validated securely

**Key:** `python:S6377`
**Type:** VULNERABILITY
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **SECURITY**: MEDIUM

## Introduction

XML signatures are a method used to ensure the integrity and authenticity of XML documents. However, if XML signatures are not validated securely,
it can lead to potential vulnerabilities.

## How To Fix (SignXML)

The following noncompliant code example verifies an XML signature without providing a trusted signing authority. This code will accept any
signature created from a generally trusted certificate, for example, a Let’s encrypt one.

#### Noncompliant code example

```

from lxml import etree
from signxml import XMLVerifier

xml_file = open("signed.xml", "rb")
xml = etree.parse(xml_file)

XMLVerifier().verify(xml) # Noncompliant

```

#### Compliant solution

```

from lxml import etree
from signxml import XMLVerifier

xml_file = open("signed.xml", "rb")
xml = etree.parse(xml_file)

cert_file = open("cert.pem", "rb")
cert = cert_file.read()
XMLVerifier().verify(xml, x509_cert=cert)

```

### How does this work?

Here, the compliant solution provides a trusted certificate to the signature validation function. This will ensure only signatures computed with
the private key associated with the provided certificate will be accepted.

## Resources

### Standards

  - OWASP - [Top 10:2021 A02:2021 - Cryptographic Failures](https://owasp.org/Top10/A02_2021-Cryptographic_Failures/)

  - OWASP - [Top 10 2017 Category A3 - Sensitive Data
  Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

  - CWE - [CWE-347 - Improper Verification of Cryptographic Signature](https://cwe.mitre.org/data/definitions/347)

  - STIG Viewer - [Application Security and
  Development: V-222608](https://stigviewer.com/stigs/application_security_and_development/2024-12-06/finding/V-222608) - The application must not be vulnerable to XML-oriented attacks.

## Root Cause

XML can be used for a wide variety of purposes. Using a signature on an XML message generally indicates this message requires authenticity and
integrity. However, if the signature validation is not properly implemented this authenticity can not be guaranteed.

### What is the potential impact?

By not enforcing secure validation, the XML Digital Signature API is more susceptible to attacks such as signature spoofing and injections.

### Increased Vulnerability to Signature Spoofing

By disabling secure validation, the application becomes more susceptible to signature spoofing attacks. Attackers can potentially manipulate the
XML signature in a way that bypasses the validation process, allowing them to forge or tamper with the signature. This can lead to the acceptance of
invalid or maliciously modified signatures, compromising the integrity and authenticity of the XML documents.

### Risk of Injection Attacks

Disabling secure validation can expose the application to injection attacks. Attackers can inject malicious code or entities into the XML document,
taking advantage of the weakened validation process. In some cases, it can also expose the application to denial-of-service attacks. Attackers can
exploit vulnerabilities in the validation process to cause excessive resource consumption or system crashes, leading to service unavailability or
disruption.
