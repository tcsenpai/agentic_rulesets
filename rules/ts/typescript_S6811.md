# DOM elements with ARIA role should only have supported properties

**Key:** `typescript:S6811`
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

## Resources

### Documentation

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [role-supports-aria-props](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/role-supports-aria-props.md)

- 
MDN web docs - [Using ARIA: Roles, states, and properties](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/ARIA_Techniques)

- 
MDN web docs - [ARIA states and properties (Reference)](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Attributes)

- 
MDN web docs - [ARIA roles (Reference)](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Roles)

### Standards

- 
W3C - [Accessible Rich Internet Applications (WAI-ARIA) 1.2](https://www.w3.org/TR/wai-aria-1.2/)

## Root Cause

ARIA properties, also known as "aria-* properties", are special attributes used in HTML to enhance the accessibility of web elements. They provide
additional semantics to help assistive technologies, like screen readers, interpret the element.

Roles, on the other hand, define what an element is or does in the context of a web page. Some elements have explicit roles, which are directly
defined by the developer. For example, a div element might be given a role of "button". Other elements have implicit roles, which are inferred based
on the type of the element. For example, an anchor tag <a href="#" /> has an implicit role of "link".

This rule ensures that the ARIA properties used on an element are ones that are supported by the role of that element. For instance, the ARIA
property `aria-required` is not supported by the role `link`. Therefore, using `aria-required` on an anchor tag would
violate this rule.

```

<div role="checkbox" aria-chekd={isChecked}>Unchecked</div> {/* Noncompliant: aria-chekd is not supported */}

```

## How To Fix

Check the spelling of the aria-* attributes and verify that they are actually supported by the element role. Remove non-compatible attributes or
replace them with the correct ones.

```

<div role="checkbox" aria-checked={isChecked}>Unchecked</div>

```
