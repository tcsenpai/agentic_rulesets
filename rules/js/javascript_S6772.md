# Spacing between inline elements should be explicit

**Key:** `javascript:S6772`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** FORMATTED (CONSISTENT)

## Impacts

- **RELIABILITY**: LOW
- **MAINTAINABILITY**: MEDIUM

**Tags:** `react`

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [jsx-child-element-spacing](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/jsx-child-element-spacing.md)

- 
React Documentation - [Writing markup with JSX](https://react.dev/learn#writing-markup-with-jsx)

- 
MDN web docs - [Spaces in
between inline and inline-block elements](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Whitespace#spaces_in_between_inline_and_inline-block_elements)

## Root Cause

React JSX differs from the HTML standard in the way it handles newline characters and surrounding whitespace. HTML collapses multiple whitespace
characters (including newlines) into a single whitespace, but JSX removes such sequences completely, leaving no space between inline elements
separated by the line break. This difference in behavior can be confusing and may result in unintended layout, for example, missing whitespace between
the link content and the surrounding text.

To avoid such issues, you should never rely on newline characters in JSX, and explicitly specify whether you want whitespace between inline
elements separated by a line break.

```

<div>{/* Noncompliant: ambiguous spacing */}
  Here is some
  <a>space</a>
</div>

<div>{/* Noncompliant: ambiguous spacing */}
  <a>No space</a>
  between these
</div>

```

To fix the issue, either insert an explicit JSX space as a string expression `{' '}`, or insert an empty comment expression `{/* 
*/}` to indicate that the two parts will be joined together with no space between them.

```

<div>
  Here is some{' '}
  <a>space</a>
</div>

<div>
  <a>No space</a>{/*
  */}between these
</div>

```
