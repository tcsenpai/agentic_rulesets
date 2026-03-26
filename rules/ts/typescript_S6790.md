# String references should not be used

**Key:** `typescript:S6790`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: LOW
- **MAINTAINABILITY**: MEDIUM

**Tags:** `react`

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [no-string-refs](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/no-string-refs.md)

- 
React Documentation - [`ref` callback function](https://react.dev/reference/react-dom/components/common#ref-callback)

- 
React Documentation - [Refs and the DOM](https://legacy.reactjs.org/docs/refs-and-the-dom.html)

- 
React Documentation - [Manipulating the DOM with Refs](https://react.dev/learn/manipulating-the-dom-with-refs)

- 
React Documentation - [`useRef`](https://react.dev/reference/react/useRef)

- 
React Documentation - [`createRef`](https://react.dev/reference/react/createRef#createref)

## Root Cause

React Refs provide a way to access DOM nodes or React elements created in the render method.

Older React versions allowed the ref attribute to be a string, like `"textInput"`, later accessible as `this.refs.textInput`.
This is considered legacy code due to multiple reasons:

- 
String `refs` make React slower as they force React to keep track of what component is currently executing.

- 
String `refs` are not composable: if a library puts a ref on the passed child, the user can’t put another ref on it.

- 
The owner of a string `ref` is determined by the currently executing component.

```

const Hello = createReactClass({
  componentDidMount() {
    const component = this.refs.hello; // Noncompliant
    // ...
  },
  render() {
    return <div ref="hello">Hello, world.</div>;
  }
});

```

Instead, reference callbacks should be used. These do not have the limitations mentioned above. When the DOM node is added to the screen, React
will call the `ref` callback with the DOM node as the argument. When that DOM node is removed, React will call your `ref`
callback with `null`. One should return `undefined` from the `ref` callback.

```

const Hello = createReactClass({
  componentDidMount() {
    const component = this.hello;
    // ...
  },
  render() {
    return <div ref={(c) => { this.hello = c; }}>Hello, world.</div>;
  }
});

```
