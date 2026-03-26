# React components should not be nested

**Key:** `typescript:S6478`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `jsx`, `performance`, `react`

## Root Cause

React components should not be nested, as their state will be lost on each re-render of their parent component, possibly introducing bugs. This
will also impact performance as child components will be recreated unnecessarily.

If the goal is to have the state reset, use a [`key`](https://react.dev/learn/preserving-and-resetting-state#option-2-resetting-state-with-a-key) instead of relying on a parent
state.

```

function Component() {
  function NestedComponent() { // Noncompliant: NestedComponent should be moved outside Component
    return <div />;
  }

  return (
    <div>
      <NestedComponent />
    </div>
  );
}

```

```

function Component() {
  return (
    <div>
      <OtherComponent footer={ () => <div /> } /> { /* Noncompliant: Component is created inside prop */ }
    </div>
  );
}

```

```

class Component extends React.Component {
  render() {
    function UnstableNestedComponent() { // Noncompliant: NestedComponent should be moved outside Component
      return <div />;
    }

    return (
      <div>
        <UnstableNestedComponent />
      </div>
    );
  }
}

```

You should refactor your code to define a component independently, passing props if needed.

```

function OutsideComponent(props) {
  return <div />;
}

function Component() {
  return (
    <div>
      <OutsideComponent />
    </div>
  );
}

```

```

function Component() {
  return <OtherComponent footer={ <div /> } />;
}

```

```

class Component extends React.Component {
  render() {
    return (
      <div>
        <OtherComponent />
      </div>
    );
  }
}

```

Component creation is allowed inside component props only if prop name starts with `render`. Make sure you are calling the prop in the
receiving component and not using it as an element.

```

function OtherComponent(props) {
  return <div>{props.renderFooter()}</div>;
}

function Component() {
  return (
    <div>
      <OtherComponent renderFooter={() => <div />} />
    </div>
  );
}

```

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [no-unstable-nested-components](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/no-unstable-nested-components.md)

- 
[React Documentation - Elements Of Different Types](https://reactjs.org/docs/reconciliation.html#elements-of-different-types)

- 
[React Documentation - Resetting state with a
key](https://react.dev/learn/preserving-and-resetting-state#option-2-resetting-state-with-a-key)
