# JSX special characters should be escaped

**Key:** `javascript:S6766`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW
- **RELIABILITY**: MEDIUM

**Tags:** `react`

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [no-unescaped-entities](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/no-unescaped-entities.md)

- 
React Documentation - [Writing markup with JSX](https://react.dev/learn#writing-markup-with-jsx)

- 
MDN web docs - [Entity codes](https://developer.mozilla.org/en-US/docs/Glossary/Entity)

## Root Cause

If JSX special characters (`>`, `}`) appear unescaped in the element body, this may be either because you simply forgot to
escape them or because there is a problem with the JSX tag or expression (for example, misplaced or duplicate closing `>` or
`}` brackets).

```

<MyComponent
  name="abc"
  foo="bar">
  x="y"> {/* Noncompliant: closing > should only be on this line */}
  Body Text
</MyComponent>

```

To fix the issue, check the structure of your JSX tag or expression - are the closing brackets correct and in the right place? If the special
character is there on purpose - you need to change it to the appropriate HTML entity.

- 
replace `>` with `&gt;`

- 
replace `}` with `&#125;`

```

<MyComponent
  name="abc"
  foo="bar"
  x="y">
  Body Text
</MyComponent>

```

The characters `<` and `{` should also be escaped, but they are not checked by this rule because it is a syntax error to
include those tokens inside of a tag.
