# Constructors should not return values

**Key:** `typescript:S6635`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-constructor-return](https://eslint.org/docs/latest/rules/no-constructor-return)

- 
MDN web docs - [constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/constructor)

## How To Fix

Do not return anything from the constructor.

#### Noncompliant code example

```

class TextMessage {
    constructor(msg) {
        this.text = msg;
        return msg; // Noncompliant
    }
}

```

#### Compliant solution

```

class TextMsg1 {
    constructor(msg) {
        this.text = msg;
    }
}

class TextMsg2 {
    constructor(msg) {
        if (!msg) {
            return; // ok to return nothing for flow control
        }
        this.text = msg;
    }
}

```

## Introduction

Constructors should not return values.

## Root Cause

JavaScript allows returning a value from a class constructor. This obscure feature is rarely used and is more likely a bug than the
developer’s intention.
