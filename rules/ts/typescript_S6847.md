# Non-interactive elements shouldn't have event handlers

**Key:** `typescript:S6847`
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
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [no-noninteractive-element-interactions](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/no-noninteractive-element-interactions.md)

- 
WCAG - [WAI-ARIA Authoring Practices Guide - Design Patterns and Widgets](https://www.w3.org/TR/wai-aria-practices-1.1/#aria_ex)

- 
MDN - [ARIA
Techniques](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/ARIA_Techniques/Using_the_button_role#Keyboard_and_focus)

## Introduction

Non-interactive HTML elements, such as `<div>` and `<span>`, are not designed to have event handlers. When these
elements are given event handlers, it can lead to accessibility issues.

## Root Cause

Attaching event handlers to non-interactive HTML elements can lead to significant accessibility issues. These elements, such as
`<div>` and `<span>`, are not designed to interact with assistive technologies like screen readers, making it
difficult for users with disabilities to navigate and interact with the website. Additionally, these elements may not be focusable or provide visual
feedback when interacted with, resulting in a confusing and potentially frustrating user experience. Therefore, to maintain an accessible and
user-friendly website, event handlers should be used exclusively with interactive elements.

The rule only considers the handlers `onClick`, `onMouseDown`, `onMouseUp`, `onKeyPress`,
`onKeyDown`, and `onKeyUp`.

## How To Fix

To fix this issue, remove the event handler from the non-interactive element and attach it to an interactive element instead. If the element is not
interactive, it should not have an event handler.

#### Noncompliant code example

```

<li onClick={() => void 0} />
<div onClick={() => void 0} role="listitem" />

```

#### Compliant solution

```

<div onClick={() => void 0} role="button" />
<div onClick={() => void 0} role="presentation" />
<input type="text" onClick={() => void 0} /> // Interactive element does not require role.
<button onClick={() => void 0} className="foo" /> // button is interactive.
<div onClick={() => void 0} role="button" aria-hidden /> // This is hidden from the screenreader.

```
