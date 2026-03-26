# Mouse events should have corresponding keyboard events

**Key:** `javascript:S1082`
**Type:** BUG
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** COMPLETE (INTENTIONAL)

## Impacts

- **RELIABILITY**: LOW

**Tags:** `accessibility`, `react`

## Resources

### Documentation

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [mouse-events-have-key-events](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/mouse-events-have-key-events.md)

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [click-events-have-key-events](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/click-events-have-key-events.md)

- 
SCR2 - [Using redundant keyboard and mouse event handlers](https://www.w3.org/TR/WCAG20-TECHS/SCR2.html)

- 
G90 - [Providing keyboard-triggered event handlers](https://www.w3.org/TR/WCAG20-TECHS/G90.html)

## Root Cause

Offering the same experience with the mouse and the keyboard allow users to pick their preferred devices.

Additionally, users of assistive technology will also be able to browse the site even if they cannot use the mouse.

This rules detects the following issues:

- 
when `onClick` is not accompanied by at least one of the following: `onKeyUp`, `onKeyDown`, `onKeyPress`.

- 
when `onmouseover`/`onmouseout` are not paired by `onfocus`/`onblur`.

## How To Fix (JSX)

Add at least one of the following event handlers `onKeyUp`, `onKeyDown`, `onKeyPress` to the element when using
`onClick` event handler.
Add corresponding event handlers `onfocus`/`onblur` to the element when using `onmouseover`/`onmouseout`
event handlers.

#### Noncompliant code example

```

<div onClick={() => {}} />

<div onMouseOver={ () => {}} }  />

```

#### Compliant solution

```

<div onClick={() => {}} onKeyDown={this.handleKeyDown} />

<div onMouseOver={ () => {} } onFocus={ () => {} } />

```

## Exceptions

This does not apply for interactive or hidden elements, eg. when using `aria-hidden="true"` attribute.
