# React "children" should not be passed as prop

**Key:** `typescript:S6748`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: LOW
- **MAINTAINABILITY**: MEDIUM

**Tags:** `react`

## Root Cause

When using JSX the component children should be passed between opening and closing tags. Passing children in a `children` prop may work
sometimes, but will lead to errors if children are passed both as nested components and `children` prop at the same time.

When not using JSX, the children should be passed to `createElement()` method as extra arguments after the `props`
object.

```

<div children='Children' />
<Foo children={<Bar />} />

React.createElement("div", { children: 'Children' })

```

To fix the code, remove the `children` prop and pass the children between opening and closing JSX tags or as extra arguments to
`createElement()` function.

```

<div>Children</div>
<Foo><Bar /></Foo>

React.createElement("div", {}, 'Children');

```

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [no-children-prop](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/no-children-prop.md)

- 
React Documentation - [Passing Props to a Component](https://react.dev/learn/passing-props-to-a-component)
