# React Context Provider values should have stable identities

**Key:** `javascript:S6481`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `jsx`, `performance`, `react`

## Root Cause

Whenever the `value` property of React context changes, React will rerender the context and all its child nodes and consumers. In
JavaScript, things like object literals or function expressions will create a new identity every time they are evaluated. Such constructions should
not be directly used as context `value` because React will always consider they have changed. This can significantly impact
performance.

```

function Component() {
  return (
    <SomeContext.Provider value={{foo: 'bar'}}> { /* Noncompliant: value is an object literal */ }
      <SomeComponent />
    </SomeContext.Provider>
  );
}

```

To avoid additional rerenders wrap the value in a `useMemo` hook. Use the `useCallback()` hook if the value is a
function.

```

function Component() {
  const obj = useMemo(() => ({foo: 'bar'}), []); // value is cached by useMemo
  return (
    <SomeContext.Provider value={obj}> { /* Compliant */ }
      <SomeComponent />
    </SomeContext.Provider>
  );
}

```

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [jsx-no-constructed-context-values](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/jsx-no-constructed-context-values.md)

- 
React Documentation - [Context Caveats](https://reactjs.org/docs/context.html#caveats)

- 
React Documentation - [Passing Data Deeply with Context](https://react.dev/learn/passing-data-deeply-with-context)

- 
React Documentation - [`useCallback` hook](https://react.dev/reference/react/useCallback)

- 
React Documentation - [`useMemo` hook](https://react.dev/reference/react/useMemo)
