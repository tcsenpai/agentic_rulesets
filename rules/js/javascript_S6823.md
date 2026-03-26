# DOM elements with the `aria-activedescendant` property should be accessible via the tab key

**Key:** `javascript:S6823`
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

## How To Fix (JSX)

Make sure that DOM elements with the `aria-activedescendant` property have a `tabIndex` property, or use an element with an
inherent one.

#### Noncompliant code example

```

<div aria-activedescendant={descendantId}>
  {content}
</div>

```

#### Compliant solution

```

<div aria-activedescendant={descendantId} tabIndex={0}>
  {content}
</div>

```

## Resources

### Documentation

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [aria-activedescendant-has-tabindex](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/aria-activedescendant-has-tabindex.md)

- 
MDN web docs - [Using ARIA: Roles, states, and properties](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/ARIA_Techniques)

- 
MDN web docs - [ARIA roles (Reference)](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Roles)

- 
MDN web docs - [`aria-activedescendant`
attribute](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Attributes/aria-activedescendant)

- 
MDN web docs - [`tabIndex` attribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/tabindex)

### Standards

- 
W3C - [Accessible Rich Internet Applications (WAI-ARIA) 1.2](https://www.w3.org/TR/wai-aria-1.2/)

- 
W3C - [Composite role](https://www.w3.org/TR/wai-aria/#composite)

## Root Cause

ARIA (Accessible Rich Internet Applications) attributes are used to enhance the accessibility of web content and web applications. These attributes
provide additional information about an element’s role, state, properties, and values to assistive technologies like screen readers.

The `aria-activedescendant` attribute is used to enhance the accessibility of composite widgets by managing focus within them. It allows
a parent element to retain active document focus while indicating which of its child elements has secondary focus. This attribute is particularly
useful in interactive components like search typeahead select lists, where the user can navigate through a list of options while continuing to type in
the input field.

This rule checks that DOM elements with the `aria-activedescendant` property either have an inherent tabIndex or declare one.
