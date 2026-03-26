# "children" and "dangerouslySetInnerHTML" should not be used together

**Key:** `javascript:S6761`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** DISTINCT (ADAPTABLE)

## Impacts

- **MAINTAINABILITY**: LOW
- **RELIABILITY**: MEDIUM

**Tags:** `react`

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [no-danger-with-children](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/no-danger-with-children.md)

- 
React Documentation - [Passing JSX as children](https://react.dev/learn/passing-props-to-a-component#passing-jsx-as-children)

- 
React Documentation - [Dangerously setting the
inner HTML](https://react.dev/reference/react-dom/components/common#dangerously-setting-the-inner-html)

## Root Cause

React has a special prop called `dangerouslySetInnerHTML` that allows you to assign a raw HTML string to the underlying DOM
`innerHTML` property. Changing `innerHTML` will replace the element’s child nodes or text content. For this reason,
`dangerouslySetInnerHTML` should never be used together with component `children` as they will conflict with each other, both
trying to set the inner content of the same element.

```

function MyComponent() {
    return ( // Noncompliant: don't use children and dangerouslySetInnerHTML at the same time
        <div dangerouslySetInnerHTML={{ __html: "HTML" }}>
            Children
        </div>
    );
}

```

To fix the issue leave either the element’s `children` or `dangerouslySetInnerHTML`, but not both.

```

function MyComponent() {
    return (
        <div dangerouslySetInnerHTML={{ __html: "HTML" }} />
    );
}

```
