# Unused React typed props should be removed

**Key:** `javascript:S6767`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `react`

## Root Cause

Leaving unused props in a React component can make the code harder to understand and maintain. Other developers may wonder why certain props are
passed to a component if they are not used. Unused props can also increase the size of the component’s memory footprint and impact performance.
This is especially true if the unused props are large objects or arrays. Furthermore, if a prop is unused, it may indicate that the developer did not
complete the implementation as he intended initially or made a mistake while writing the component.

To avoid these issues, you should remove any unused props from React components. This helps keep the codebase clean, improves performance, and
enhances code readability.

### Known Issues/Limitations

False Positives SFC
Stateless Function Components (SFCs) accept props as an argument and return a JSX expression. Even if the function gets called from a component, the
props that are only used inside the component are not be considered used by a component. See references for more details.

Props consumed inside helper functions
When the entire `this.props` or `props` object is passed as an argument to a helper function (e.g.,
`getStyle(this.props)`), individual props consumed inside that function are considered used and will not be reported.

## How To Fix (PropTypes)

#### Noncompliant code example

```

import PropTypes from 'prop-types';
import React from 'react';

class Hello extends React.Component {
  render() {
    return (
      <h1>Hello</h1>
    );
  }
}

Hello.propTypes = {
  name: PropTypes.string
};

```

#### Compliant solution

```

import PropTypes from 'prop-types';
import React from 'react';

class Hello extends React.Component {
  render() {
    return (
      <h1>Hello {this.props.name}</h1>
    );
  }
}

Hello.propTypes = {
  name: PropTypes.string
};

```

## How To Fix (TypeScript)

#### Noncompliant code example

```

import React from 'react';

type Props = {
  name: string;
}

class Hello extends React.Component<Props> {
  render() {
    return <div>Hello</div>;
  }
}

```

#### Compliant solution

```

import React from 'react';

type Props = {
  name: string;
};

class Hello extends React.Component<Props> {
  render() {
    return <div>Hello {this.props.name}</div>;
  }
}

```

#### Compliant solution — props consumed via helper delegation

```

import React from 'react';
import { getStyle } from './helpers';

type BarProps = {
  barOffset?: number[];
  barRatio?: number;
};

class Bar extends React.Component<BarProps> {
  render() {
    const style = getStyle(this.props); // props consumed inside helper
    return <path style={style} />;
  }
}

```

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [no-unused-prop-types](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/no-unused-prop-types.md)

- 
React Documentation - [Passing Props to a Component](https://react.dev/learn/passing-props-to-a-component)

- 
React Documentation - [static propTypes](https://react.dev/reference/react/Component#static-proptypes)

- 
React Documentation - [TypeScript with React Components](https://react.dev/learn/typescript#typescript-with-react-components)

- 
ESLint React Plugin Known Limitations - [https://github.com/jsx-eslint/eslint-plugin-react/blob/master/docs/rules/no-unused-prop-types.md#known-issueslimitations](https://github.com/jsx-eslint/eslint-plugin-react/blob/master/docs/rules/no-unused-prop-types.md#known-issueslimitations)
