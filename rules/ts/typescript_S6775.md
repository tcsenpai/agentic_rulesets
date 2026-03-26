# All "defaultProps" should have non-required PropTypes

**Key:** `typescript:S6775`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `react`

## Root Cause

React Legacy APIs provide a way to define the default values for props and check the prop types at runtime. This rule verifies if a
`defaultProps` definition does have a corresponding `propTypes` definition. If it is missing, this could be the result of errors
in refactoring or a spelling mistake.

It is also an error if a `defaultProp` has `propType` that is marked as `isRequired`.

## How To Fix (PropTypes)

```

function MyComponent({foo, bar}) {
  return <div>{foo}{bar}</div>;
}

MyComponent.propTypes = {
  foo: React.PropTypes.string.isRequired,
};

MyComponent.defaultProps = {
  foo: "foo", // Noncompliant: foo is a required prop
  bar: "bar", // Noncompliant: bar propType is missing
};

```

To fix the issue, verify that each `defaultProp` has a corresponding `propType` definition and is not marked as
`isRequired`.

```

function MyComponent({foo, bar}) {
  return <div>{foo}{bar}</div>;
}

MyComponent.propTypes = {
  foo: React.PropTypes.string,
  bar: React.PropTypes.string,
};

MyComponent.defaultProps = {
  foo: "foo",
  bar: "bar",
};

```

## How To Fix (TypeScript)

```

type Props = {
  foo: string,
  bar?: string
}

function MyComponent({foo, bar}: Props) {
  return <div>{foo}{bar}</div>;
}

MyComponent.defaultProps = {
  foo: "foo", // Noncompliant: foo is a required prop
  bar: "bar",
};

```

To fix the issue, verify that each `defaultProp` has a corresponding type definition and is marked as optional.

```

type Props = {
  foo?: string,
  bar?: string
}

function MyComponent({foo, bar}: Props) {
  return <div>{foo}{bar}</div>;
}

MyComponent.defaultProps = {
  foo: "foo",
  bar: "bar",
};

```

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [default-props-match-prop-types](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/default-props-match-prop-types.md)

- 
React Documentation - [TypeScript with React Components](https://react.dev/learn/typescript#typescript-with-react-components)

- 
React Documentation - [Specifying a default value
for a prop](https://react.dev/learn/passing-props-to-a-component#specifying-a-default-value-for-a-prop)

- 
React Documentation - [Typechecking With PropTypes](https://legacy.reactjs.org/docs/typechecking-with-proptypes.html)
