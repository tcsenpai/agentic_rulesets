# Prefer tag over ARIA role

**Key:** `typescript:S6819`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `accessibility`, `react`

## Resources

### Documentation

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [prefer-tag-over-role](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/prefer-tag-over-role.md)

- 
MDN web docs - [Using ARIA: Roles, states, and properties](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/ARIA_Techniques)

- 
MDN web docs - [ARIA roles (Reference)](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Roles)

### Standards

- 
W3C - [Accessible Rich Internet Applications (WAI-ARIA) 1.2](https://www.w3.org/TR/wai-aria-1.2/)

## Root Cause

ARIA (Accessible Rich Internet Applications) roles are used to make web content and web applications more accessible to people with disabilities.
However, you should not use an ARIA role on a generic element (like `span` or `div`) if there is a semantic HTML tag with
similar functionality, just use that tag instead.

For example, instead of using a div element with a button role (`<div role="button">Click me</div>`), you should just use a
button element (`<button>Click me</button>`).

Semantic HTML tags are generally preferred over ARIA roles for accessibility due to their built-in functionality, universal support by browsers and
assistive technologies, simplicity, and maintainability. They come with inherent behaviors and keyboard interactions, reducing the need for additional
JavaScript. Semantic HTML also enhances SEO by helping search engines better understand the content and structure of web pages. While ARIA roles are
useful, they should be considered a last resort when no suitable HTML element can provide the required behavior or semantics.

```

<div role="button" onClick={handleClick} /* Noncompliant */>Click me</div>

```

Replace the ARIA role with an appropriate HTML tag.

```

<button onClick={handleClick}>Click me</button>

```
