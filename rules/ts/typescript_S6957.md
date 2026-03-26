# Deprecated React APIs should not be used

**Key:** `typescript:S6957`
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

Deprecated methods are functions or properties that are no longer recommended and are likely to be removed in future updates of the library. They
are often replaced with newer methods that offer better performance, security, or usability.

Using deprecated methods in React can lead to the following issues:

- 
**Code Maintainability**: As deprecated methods are removed in future versions, the code will break if not updated. This can lead to
increased time and effort in code maintenance.

- 
**Performance**: Newer methods often come with performance improvements. Using deprecated methods can lead to slower app performance.

- 
**Security**: Deprecated methods may have known security issues that are fixed in newer methods.

```

import React, { useState, useEffect } from 'react';

function MyComponent(props) {
  const [state, setState] = useState(initialState);

  componentWillReceiveProps(nextProps) { // Noncompliant: deprecated lifecycle method
    // Some code here...
  }

  componentWillUpdate(nextProps, nextState) { // Noncompliant: deprecated lifecycle method
    // Some code here...
  }

  render() {
    return <div>Hello World</div>;
  }
}

```

To fix this issue, check React’s upgrading guide, replace the deprecated methods with their newer counterparts, and adapt your
component’s implementation accordingly.

```

import React, { useState, useEffect } from 'react';

function MyComponent(props) {
  const [state, setState] = useState(initialState);

  // Using useEffect to replace deprecated lifecycle methods
  useEffect(() => {
    // Code to run on component update
  }, [props]); // This will run when `props` changes

  return <div>Hello World</div>;
}

```

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [no-deprecated](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/no-deprecated.md)

- 
React Documentation - [React Reference Overview](https://react.dev/reference/react)
