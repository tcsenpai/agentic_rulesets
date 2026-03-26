# iFrames must have a title

**Key:** `javascript:S1090`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: LOW

**Tags:** `accessibility`, `react`

## How To Fix

To fix missing iframe titles, you simply need to add a `title` attribute to your `<iframe>` element. The value of this
attribute should be a brief description of the iframe’s content.

#### Noncompliant code example

```

function iframe() {
    return (
        <iframe src="https://openweathermap.org"></iframe> // Noncompliant
    );
}

```

#### Compliant solution

```

function iframe() {
    return (
        <iframe src="https://openweathermap.org" title="Weather forecasts, nowcasts and history"></iframe>
    );
}

```

## Root Cause

An iframe, or inline frame, is an HTML document embedded inside another HTML document on a website. The iframe HTML element is often used to insert
content from another source, such as an advertisement, into a web page.

In the context of web accessibility, `<iframe>`'s should have a `title` attribute. This is because screen readers for
the visually impaired use this title to help users understand the content of the iframe.

Without a title, it can be difficult for these users to understand the context or purpose of the iframe’s content.

## Resources

### Documentation

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [iframe-has-title](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/iframe-has-title.md)

- 
MDN web docs - [iframe element](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/iframe)

- 
WCAG - [Bypass Blocks](https://www.w3.org/WAI/WCAG21/Understanding/bypass-blocks)

- 
WCAG - [Name, Role, Value](https://www.w3.org/WAI/WCAG21/Understanding/name-role-value)
