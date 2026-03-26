# HTML elements should have a valid language attribute

**Key:** `javascript:S5254`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `accessibility`, `react`

## Introduction

HTML documents should have a valid IETF’s BCP 47 `lang` attribute.

## Resources

### Documentation

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [lang](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/lang.md)

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [html-has-lang](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/html-has-lang.md)

- 
W3C, [Language tags in HTML and XML](https://www.w3.org/International/articles/language-tags/)

## Root Cause

Screen readers require a specified language to function correctly. Without it, they default to the user’s set language, causing issues for
multilingual users. Specifying a valid language ensures correct pronunciation and a less confusing experience.

## How To Fix

Add a `lang` attribute with a valid IETF BCP 47 value.

#### Noncompliant code example

```

<html></html>

```

#### Compliant solution

```

<html lang="en"></html>

```
