# Anchors should contain accessible content

**Key:** `typescript:S6827`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: LOW
- **MAINTAINABILITY**: LOW

**Tags:** `accessibility`, `react`

## How To Fix

Ensure that anchors either have content or an `aria-label` or `title` attribute, and they should not use the
`aria-hidden` property.

#### Noncompliant code example

```

<a aria-hidden>link to my site</a>

```

#### Compliant solution

```

<a>link to my site</a>

```

## Resources

### Documentation

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [anchor-has-content](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/anchor-has-content.md)

- 
MDN web docs - [`<a>`: The Anchor element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/a)

- 
MDN web docs - [`aria-hidden` attribute](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Attributes/aria-hidden)

### Standards

- 
W3C - [Link purpose](https://www.w3.org/WAI/WCAG21/Understanding/link-purpose-in-context)

## Root Cause

Anchors, represented by the `a` tag in HTML, usually contain a hyperlink that users can click to navigate to different sections of a
website or different websites altogether.

However, when anchors do not have content or when the content is hidden from screen readers using the `aria-hidden` property,
it creates a significant accessibility issue. If an anchor’s content is hidden or non-existent, visually impaired users may not be able to
understand the purpose of the anchor or navigate the website effectively.

This rule checks that anchors do not use the `aria-hidden` property and have content provided either between the tags or as
`aria-label` or `title` property.
