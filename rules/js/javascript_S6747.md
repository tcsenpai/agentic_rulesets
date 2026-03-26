# JSX elements should not use unknown properties and attributes

**Key:** `javascript:S6747`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: LOW
- **MAINTAINABILITY**: MEDIUM

**Tags:** `react`

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [no-unknown-property](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/no-unknown-property.md)

- 
[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) - Rule [aria-props](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/aria-props.md)

- 
MDN web docs - [HTML attribute reference](https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes)

- 
MDN web docs - [HTML global attributes](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes)

- 
MDN web docs - [SVG attribute reference](https://developer.mozilla.org/en-US/docs/Web/SVG/Attribute)

- 
MDN web docs - [ARIA states and properties](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Attributes)

- 
MDN web docs - [data-*](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes/data-*)

- 
React Documentation - [Standard DOM props](https://react.dev/reference/react-dom/components/common#common-props)

## How To Fix

Replace any unknown property or attribute with a known one, or add it to the list of exceptions.

#### Noncompliant code example

```

class Welcome extends React.Component {
  render() {
    return <div class="hello">Hello, World!</div>; // Noncompliant: 'class' is a reserved keyword in JavaScript
  }
}

```

#### Compliant solution

```

class Welcome extends React.Component {
  render() {
    return <div className="hello">Hello, World!</div>;
  }
}

```

#### Noncompliant code example

```

const Image = <img source={myImage} />; // Noncompliant: The 'img' tag does not recognize any 'source' attribute

```

#### Compliant solution

```

const Image = <img src={myImage} />;

```

## Root Cause

React components often render HTML elements, and developers can pass various props (properties) to these elements. However, React has its own set
of supported properties and attributes, and it’s essential to avoid using unknown or invalid properties when working with such elements to
prevent unexpected behavior at runtime.

The rule reports any instances where you are using a property or attribute that is not recognized by React or the HTML element you are
rendering.

## Parameters

### `whitelist`
Comma-separated list of property and attribute names to ignore
- **Type:** STRING
