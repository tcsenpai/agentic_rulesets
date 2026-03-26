# Redundant JSX fragments should be removed

**Key:** `javascript:S6749`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** DISTINCT (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `react`

## Root Cause

JSX fragments is a feature that allows you to group multiple elements together without adding an extra DOM element. They are a way to return
multiple elements from a component’s render method without requiring a wrapping parent element.

However, a fragment is redundant if it contains only one child, or if it is the child of an HTML element.

```

<><Foo /></>;    // Noncompliant: The fragment has only one child
<p><>foo</></p>; // Noncompliant: The fragment is the child of the HTML element 'p'

```

You can safely remove the redundant fragment while preserving the original behaviour.

```

<Foo />;
<p>foo</p>;

```

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [jsx-no-useless-fragment](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/jsx-no-useless-fragment.md)

- 
React Documentation - [Fragments](https://react.dev/reference/react/Fragment)
