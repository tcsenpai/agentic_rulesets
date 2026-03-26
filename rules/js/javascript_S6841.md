# "tabIndex" values should be 0 or -1

**Key:** `javascript:S6841`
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

If you need to make an element focusable that isn’t by default (like a `<div>` or `<span>`), you can use
`tabIndex="0"`. This will add the element to the natural tab order based on its position in the HTML. Otherwise, either remove the
`tabIndex` value or use `tabIndex="-1"` to remove the element from the tab order.

#### Noncompliant code example

```

function MyDiv() {
    return (
        <div>
            <span tabIndex="5">foo</span> // Noncompliant
            <span tabIndex="3">bar</span> // Noncompliant
            <span tabIndex="1">baz</span> // Noncompliant
            <span tabIndex="2">qux</span> // Noncompliant
        </div>
    );
}

```

#### Compliant solution

```

function MyDiv() {
    return (
        <div>
            <span tabIndex="0">foo</span>
            <span tabIndex="-1">bar</span>
            <span tabIndex={0}>baz</span>
            <span>qux</span>
        </div>
    );
}

```

## Resources

### Documentation

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [tabindex-no-positive](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/tabindex-no-positive.md)

- 
MDN web docs - [tabindex](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/tabindex)

- 
WCAG - [Focus Order](https://www.w3.org/WAI/WCAG21/Understanding/focus-order)

## Root Cause

Positive `tabIndex` values can disrupt the natural tab order of the webpage. This can be confusing for screen reader users who rely on a
logical tab order to navigate through the content. If the tab order doesn’t match the visual or logical order of elements, users may struggle to
understand the page structure.

Therefore, it’s recommended to avoid using positive `tabIndex` values.
