# "setState" should use a callback when referencing the previous state

**Key:** `typescript:S6756`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM
- **MAINTAINABILITY**: MEDIUM

**Tags:** `react`

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [no-access-state-in-setstate](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/no-access-state-in-setstate.md)

- 
React Documentation - [setState](https://react.dev/reference/react/Component#setstate)

- 
React Documentation - [setState caveats](https://react.dev/reference/react/Component#setstate-caveats)

## Root Cause

In React, calling `setState` is the primary way to update a component’s state. However, calling `setState` is often
asynchronous. React batches state updates for performance reasons, which means that when you call `setState`, React doesn’t
immediately update the state and trigger a re-render. Instead, it schedules the update for later, and multiple `setState` calls within the
same event handler or function may be batched together. This can lead to unexpected behavior if you assume that state updates are immediate.
Therefore, you should not rely on their values for calculating the next state.

```

function increment() {
  this.setState({count: this.state.count + 1}); // Noncompliant
}

```

To mitigate this, you should use functional updates when the new state depends on the previous state, ensuring that you’re always working
with the latest state. This can be done with a second form of `setState` that accepts a function rather than an object.

```

function increment() {
  this.setState(prevState => ({count: prevState.count + 1}));
}

```
