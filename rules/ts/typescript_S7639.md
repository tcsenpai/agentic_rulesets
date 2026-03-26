# Wallet phrases should not be hard-coded

**Key:** `typescript:S7639`
**Type:** VULNERABILITY
**Severity:** BLOCKER
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **SECURITY**: BLOCKER

**Tags:** `cwe`

## Introduction

Secret leaks often occur when a sensitive piece of authentication data is
stored with the source code of an application. Considering the source code is
intended to be deployed across multiple assets, including source code
repositories or application hosting servers, the secrets might get exposed to an
unintended audience.

## Resources

### Documentation

- 
AWS Documentation - [What is AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html)

- 
Azure Documentation - [Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/)

- 
Google Cloud - [Secret Manager documentation](https://cloud.google.com/secret-manager/docs)

- 
HashiCorp Developer - [Vault Documentation](https://developer.hashicorp.com/vault/docs)

### Standards

- 
OWASP - [Top 10 2021 - Category A7 - Identification and
Authentication Failures](https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/)

- 
OWASP - [Top 10 2017 - Category A2 - Broken Authentication](https://owasp.org/www-project-top-ten/2017/A2_2017-Broken_Authentication)

- 
CWE - [CWE-798 - Use of Hard-coded Credentials](https://cwe.mitre.org/data/definitions/798)

- 
CWE - [CWE-259 - Use of Hard-coded Password](https://cwe.mitre.org/data/definitions/259)

## How To Fix

### Immediately generate a new wallet

You cannot change the seed phrase for an existing wallet. A seed phrase is the
master key from which all your wallet’s private keys are mathematically derived.

Therefore, the correct procedure is not to "change" the phrase, but to move your
funds to a new wallet with a new seed phrase.

Then, transfer the assets from the old wallet to the new one.

### Store the phrase in a secure location

Store this new backup in an extremely secure, offline location. Do not take
a photo of it or store it on any internet-connected device.

If you need to store it digitally, consider using a hardware wallet or a
dedicated secret vault.

#### Noncompliant code example

```

import { HDNodeWallet } from 'ethers'

const mnemonic = 'donate clutch sport betray purpose monitor lift blame slide spin crunch marriage'
const mnemonicWallet = HDNodeWallet.fromPhrase(mnemonic) // Noncompliant

```

#### Compliant solution

```

import { HDNodeWallet } from 'ethers'

const mnemonic = process.env.SECRET
const mnemonicWallet = HDNodeWallet.fromPhrase(mnemonic)

```

### How does this work?

While the noncompliant code example contains a hard-coded seed phrase, the
compliant solution retrieves the secret’s value from its environment.

This allows it to have an environment-dependent secret value and avoids storing
the phrase in the source code itself.

## Root Cause

In most cases, trust boundaries are violated when a secret is exposed in a
source code repository or an uncontrolled deployment environment.
Unintended people who don’t need to know the secret might get access to it. They
might then be able to use it to gain unwanted access to associated services or
resources.

The trust issue can be more or less severe depending on the people’s role and
entitlement.

In that case, the wallet seed phrase, also known as a recovery phrase or
mnemonic seed, is arguably the most critical element in managing cryptocurrency.

Its importance cannot be overstated, as it serves as the master key to entire
crypto portfolios.

### What is the potential impact?

The consequences vary greatly by situation and by audience.

Below is the critical impact of an attacker accessing the wallet phrase.

#### Cryptocurrency theft

Access to your seed phrase means complete control over your wallet.  An attacker
can import your wallet on their own device and drain all your assets to their
own address.

Due to the irreversible nature of blockchain transactions, there is no way to
undo the theft.
