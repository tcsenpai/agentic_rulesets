# Reading the Standard Input is security-sensitive

**Key:** `javascript:S4829`
**Type:** SECURITY_HOTSPOT
**Severity:** CRITICAL
**Status:** DEPRECATED
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

## How To Fix

## Recommended Secure Coding Practices

[Sanitize](https://www.owasp.org/index.php/Input_Validation_Cheat_Sheet) all data read from the standard input before using it.

## Sensitive Code Example

```

// The process object is a global that provides information about, and control over, the current Node.js process
// All uses of process.stdin are security-sensitive and should be reviewed

process.stdin.on('readable', () => {
	const chunk = process.stdin.read(); // Sensitive
	if (chunk !== null) {
		dosomething(chunk);
	}
});

const readline = require('readline');
readline.createInterface({
	input: process.stdin // Sensitive
}).on('line', (input) => {
	dosomething(input);
});

```

## See

- 
CWE - [CWE-20 - Improper Input Validation](https://cwe.mitre.org/data/definitions/20)

## Root Cause

This rule is deprecated, and will eventually be removed.

Reading Standard Input is security-sensitive. It has led in the past to the following vulnerabilities:

- 
[CVE-2005-2337](https://www.cve.org/CVERecord?id=CVE-2005-2337)

- 
[CVE-2017-11449](https://www.cve.org/CVERecord?id=CVE-2017-11449)

It is common for attackers to craft inputs enabling them to exploit software vulnerabilities. Thus any data read from the standard input (stdin)
can be dangerous and should be validated.

This rule flags code that reads from the standard input.

## Assess The Problem

## Ask Yourself Whether

- 
data read from the standard input is not sanitized before being used.

You are at risk if you answered yes to this question.
