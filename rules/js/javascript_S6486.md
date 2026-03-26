# JSX list components keys should match up between renders

**Key:** `javascript:S6486`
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

## Resources

### Documentation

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
[S6479](/organizations/kynesyslabs/rules?open=javascript%3AS6479&rule_key=javascript%3AS6479) - JSX list components should not use array indexes as key

## Root Cause

To optimize the rendering of React list components, a unique identifier (UID) is required in the `key` attribute for each list item.
This UID lets React identify the item throughout its lifetime.  Using generated values like `Math.random()` or `Date.now()` is
discouraged as their return value will differ between calls, causing the keys to not match up between renders, recreating the DOM. Also, this may
cause bugs if values collide.

```

function Blog(props) {
  return (
    <ul>
      {props.posts.map((post) =>
        <li key={Math.random()}> <!-- Noncompliant: Since the 'key' will be different on each render, React will update the DOM unnecessarily -->
          {post.title}
        </li>
      )}
    </ul>
  );
}

```

To fix it, use a string or a number that uniquely identifies the list item. The key must be unique among its siblings, not globally.

If the data comes from a database, database IDs are already unique and are the best option. Otherwise, use a counter or a UUID generator.

Avoid using array indexes since, even if they are unique, the order of the elements may change.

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
