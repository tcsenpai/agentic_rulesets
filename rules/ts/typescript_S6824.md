# No ARIA role or property for unsupported DOM elements

**Key:** `typescript:S6824`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: LOW
- **MAINTAINABILITY**: MEDIUM

**Tags:** `accessibility`, `react`

## How To Fix

Check if you are using ARIA roles or `aria-*` attributes in unsupported DOM elements.

```

<title aria-hidden="false">My beautiful web page</title>

```

To fix the code, remove the extra ARIA role or `aria-*` attributes from the unsupported DOM elements.

```

<title>My beautiful web page</title>

```

## Root Cause

ARIA (Accessible Rich Internet Applications) attributes are used to enhance the accessibility of web content and web applications. These attributes
provide additional information about an element’s role, state, properties, and values to assistive technologies like screen readers.

This rule checks that ARIA roles or `aria-*` attributes are not used in unsupported DOM elements, which are mostly invisible such as
`meta`, `html` or `head`.

## Resources

### Documentation

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [aria-unsupported-elements](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/aria-unsupported-elements.md)

- 
MDN web docs - [Using ARIA: Roles, states, and properties](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/ARIA_Techniques)

- 
MDN web docs - [ARIA roles (Reference)](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Roles)

### Standards

- 
W3C - [Accessible Rich Internet Applications (WAI-ARIA) 1.2](https://www.w3.org/TR/wai-aria-1.2/)
