# Interactive DOM elements should not have non-interactive ARIA roles

**Key:** `javascript:S6843`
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

## Resources

### Documentation

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [no-interactive-element-to-noninteractive-role](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/no-interactive-element-to-noninteractive-role.md)

- 
WCAG - [Name, Role, Value](https://www.w3.org/WAI/WCAG21/Understanding/name-role-value)

- 
WCAG - [WAI-ARIA Roles](https://www.w3.org/TR/wai-aria-1.1/#usage_intro)

- 
MDN web docs - [WAI-ARIA Roles](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Roles)

## Root Cause

Interactive DOM elements are elements that users can interact with. These include buttons, links, form inputs, and other elements that can be
clicked, focused, or otherwise manipulated by the user. ARIA roles, on the other hand, are used to improve accessibility by providing additional
semantic information about an element’s purpose and behavior. ARIA roles can be divided into two categories: interactive roles and
non-interactive roles.

Interactive ARIA roles are used for elements that a user can interact with, such as buttons or sliders. Non-interactive ARIA roles are used for
elements that are not meant to be interacted with, such as content containers or landmarks. Examples of non-interactive ARIA roles include
`article`, `banner`, `complementary`, `contentinfo`, `definition`, `directory`,
`document`, `feed`, `figure`, `group`, `heading`, `img`, `list`,
`listitem`, `math`, `none`, `note`, `presentation`, `region`,
`separator`, `status`, `term`, and `tooltip`.

Interactive DOM elements should not have non-interactive ARIA roles because it can confuse assistive technologies and their users. For example, if
a button (an interactive element) is given a non-interactive ARIA role like `article`, it can mislead users into thinking that the button
is just a piece of content, not something they can interact with. This can lead to a poor user experience, especially for users who rely on assistive
technologies to navigate the web.

Therefore, it’s important to ensure that interactive DOM elements are not given non-interactive ARIA roles.

## How To Fix

Ensure that interactive DOM elements are not given non-interactive ARIA roles.

#### Noncompliant code example

```

function myButton() {
    return <button role="article">Click me!</button>; // Noncompliant; "button" is interactive, but "article" isn't
}

```

#### Compliant solution

```

function myButton() {
    return <button role="button">Click me!</button>;
}

```
