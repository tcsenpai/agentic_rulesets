# Encrypting data is security-sensitive

**Key:** `python:S4787`
**Type:** SECURITY_HOTSPOT
**Severity:** CRITICAL
**Status:** DEPRECATED
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Tags:** `deprecated`

## Root Cause

This rule is deprecated; use [S4426](/organizations/kynesyslabs/rules?open=python%3AS4426&rule_key=python%3AS4426), [S5542](/organizations/kynesyslabs/rules?open=python%3AS5542&rule_key=python%3AS5542), [S5547](/organizations/kynesyslabs/rules?open=python%3AS5547&rule_key=python%3AS5547) instead.

Encrypting data is security-sensitive. It has led in the past to the following vulnerabilities:

  - [CVE-2017-7902](https://www.cve.org/CVERecord?id=CVE-2017-7902)

  - [CVE-2006-1378](https://www.cve.org/CVERecord?id=CVE-2006-1378)

  - [CVE-2003-1376](https://www.cve.org/CVERecord?id=CVE-2003-1376)

Proper encryption requires both the encryption algorithm and the key to be strong. Obviously the private key needs to remain secret and be renewed
regularly. However these are not the only means to defeat or weaken an encryption.

This rule flags function calls that initiate encryption/decryption.

## How To Fix

## Recommended Secure Coding Practices

  - Generate encryption keys using secure random algorithms.

  - When generating cryptographic keys (or key pairs), it is important to use a key length that provides enough entropy against brute-force attacks.
  For the Blowfish algorithm the key should be at least 128 bits long, while for the RSA algorithm it should be at least 2048 bits long.

  - Regenerate the keys regularly.

  - Always store the keys in a safe location and transfer them only over safe channels.

  - If there is an exchange of cryptographic keys, check first the identity of the receiver.

  - Only use strong encryption algorithms. Check regularly that the algorithm is still deemed secure. It is also imperative that they are
  implemented correctly. Use only encryption libraries which are deemed secure. Do not define your own encryption algorithms as they will most
  probably have flaws.

  - When a nonce is used, generate it randomly every time.

  - When using the RSA algorithm, incorporate an Optimal Asymmetric Encryption Padding (OAEP).

  - When CBC is used for encryption, the IV must be random and unpredictable. Otherwise it exposes the encrypted value to crypto-analysis attacks
  like "Chosen-Plaintext Attacks". Thus a secure random algorithm should be used. An IV value should be associated to one and only one encryption
  cycle, because the IV’s purpose is to ensure that the same plaintext encrypted twice will yield two different ciphertexts.

  - The Advanced Encryption Standard (AES) encryption algorithm can be used with various modes. Galois/Counter Mode (GCM) with no padding should be
  preferred to the following combinations which are not secured:
    

        - Electronic Codebook (ECB) mode: Under a given key, any given plaintext block always gets encrypted to the same ciphertext block. Thus, it
      does not hide data patterns well. In some senses, it doesn’t provide serious message confidentiality, and it is not recommended for use in
      cryptographic protocols at all.

        - Cipher Block Chaining (CBC) with PKCS#5 padding (or PKCS#7) is susceptible to padding oracle attacks.

    

## Sensitive Code Example

`cryptography` module

```

from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305, AESGCM, AESCCM
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.ciphers import Cipher

def encrypt(key):
    Fernet(key)  # Sensitive
    ChaCha20Poly1305(key)  # Sensitive
    AESGCM(key)  # Sensitive
    AESCCM(key)  # Sensitive

private_key = rsa.generate_private_key()  # Sensitive

def encrypt2(algorithm, mode, backend):
    Cipher(algorithm, mode, backend)  # Sensitive

```

`pynacl` library

```

from nacl.public import Box
from nacl.secret import SecretBox

def public_encrypt(secret_key, public_key):
    Box(secret_key, public_key)  # Sensitive

def secret_encrypt(key):
    SecretBox(key)  # Sensitive

```

## See

  - OWASP - [Top 10 2017 Category A3 - Sensitive Data
  Exposure](https://owasp.org/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure)

  - OWASP - [Top 10 2017 Category A6 - Security
  Misconfiguration](https://owasp.org/www-project-top-ten/2017/A6_2017-Security_Misconfiguration)

  - CWE - [CWE-321 - Use of Hard-coded Cryptographic Key](https://cwe.mitre.org/data/definitions/321)

  - CWE - [CWE-322 - Key Exchange without Entity Authentication](https://cwe.mitre.org/data/definitions/322)

  - CWE - [CWE-323 - Reusing a Nonce, Key Pair in Encryption](https://cwe.mitre.org/data/definitions/323)

  - CWE - [CWE-324 - Use of a Key Past its Expiration Date](https://cwe.mitre.org/data/definitions/324)

  - CWE - [CWE-325 - Missing Required Cryptographic Step](https://cwe.mitre.org/data/definitions/325)

  - CWE - [CWE-326 - Inadequate Encryption Strength](https://cwe.mitre.org/data/definitions/326)

  - CWE - [CWE-327 - Use of a Broken or Risky Cryptographic Algorithm](https://cwe.mitre.org/data/definitions/327)

## Assess The Problem

## Ask Yourself Whether

  - the private key might not be random, strong enough or the same key is reused for a long long time.

  - the private key might be compromised. It can happen when it is stored in an unsafe place or when it was transferred in an unsafe manner.

  - the key exchange is made without properly authenticating the receiver.

  - the encryption algorithm is not strong enough for the level of protection required. Note that encryption algorithms strength decreases as time
  passes.

  - the chosen encryption library is deemed unsafe.

  - a nonce is used, and the same value is reused multiple times, or the nonce is not random.

  - the RSA algorithm is used, and it does not incorporate an Optimal Asymmetric Encryption Padding (OAEP), which might weaken the encryption.

  - the CBC (Cypher Block Chaining) algorithm is used for encryption, and it’s IV (Initialization Vector) is not generated using a secure random
  algorithm, or it is reused.

  - the Advanced Encryption Standard (AES) encryption algorithm is used with an unsecure mode. See the recommended practices for more
  information.

You are at risk if you answered yes to any of those questions.
