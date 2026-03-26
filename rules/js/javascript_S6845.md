# Non-interactive DOM elements should not have the `tabIndex` property

**Key:** `javascript:S6845`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW
- **RELIABILITY**: MEDIUM

**Tags:** `accessibility`, `react`

## How To Fix

Simply remove the `tabIndex` attribute or set it to `"-1"` to fix the issue.

#### Noncompliant code example

```

<div tabIndex="0" />

```

#### Compliant solution

```

<div />

```

## Resources

### Documentation

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [no-noninteractive-tabindex](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/no-noninteractive-tabindex.md)

- 
MDN web docs - [tabindex](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/tabindex)

- 
The a11y project - [Use the tabindex attribute](https://www.a11yproject.com/posts/how-to-use-the-tabindex-attribute/)

## Root Cause

The misuse of the `tabIndex` attribute can lead to several issues:

- 
Navigation Confusion: It can confuse users who rely on keyboard navigation, as they might expect to tab through interactive elements like links and
buttons, not static content.

- 
Accessibility Issues: It can create accessibility problems, as assistive technologies provide their own page navigation mechanisms based on the HTML
of the page. Adding unnecessary tabindexes can disrupt this.

- 
Increased Tab Ring Size: It unnecessarily increases the size of the page’s tab ring, making navigation more cumbersome.

## Introduction

Navigation using the Tab key should be restricted to elements on the page that users can interact with.
