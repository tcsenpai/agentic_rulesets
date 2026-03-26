# JSX list components should not use array indexes as key

**Key:** `typescript:S6479`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `jsx`, `performance`, `react`

## Root Cause

To optimize the rendering of React list components, a unique identifier (UID) is required for each list item. This UID lets React identify the item
throughout its lifetime. Avoid array indexes since the order of the items may change, which will cause keys to not match up between renders,
recreating the DOM. It can negatively impact performance and may cause issues with the component state.

```

function Blog(props) {
  return (
    <ul>
      {props.posts.map((post, index) =>
        <li key={index}> <!-- Noncompliant: When 'posts' are reordered, React will need to recreate the list DOM -->
          {post.title}
        </li>
      )}
    </ul>
  );
}

```

To fix it, use a string or a number that uniquely identifies the list item. The key must be unique among its siblings, not globally.

If the data comes from a database, database IDs are already unique and are the best option. Otherwise, use a counter or a UUID generator.

```

function Blog(props) {
  return (
    <ul>
      {props.posts.map((post) =>
        <li key={post.id}>
          {post.title}
        </li>
      )}
    </ul>
  );
}

```

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [no-array-index-key](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/no-array-index-key.md)

- 
React Documentation - [Rendering lists](https://react.dev/learn/rendering-lists#rules-of-keys)

- 
React Documentation - [Recursing On Children](https://reactjs.org/docs/reconciliation.html#recursing-on-children)

- 
MDN web docs - [Crypto: randomUUID() method](https://developer.mozilla.org/en-US/docs/Web/API/Crypto/randomUUID)

- 
Wikipedia - [UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier)

### Related rules

- 
[S6477](/organizations/kynesyslabs/rules?open=javascript%3AS6477&rule_key=javascript%3AS6477) - JSX list components should have a key property

- 
[S6486](/organizations/kynesyslabs/rules?open=javascript%3AS6486&rule_key=javascript%3AS6486) - JSX list components keys should match up between renders
