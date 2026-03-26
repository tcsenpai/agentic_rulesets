# Comments inside JSX expressions should be enclosed in curly braces

**Key:** `typescript:S6438`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `react`

## Resources

### Documentation

- 
[eslint-plugin-react](https://github.com/jsx-eslint/eslint-plugin-react) - Rule [jsx-no-comment-textnodes](https://github.com/jsx-eslint/eslint-plugin-react/blob/HEAD/docs/rules/jsx-no-comment-textnodes.md)

- 
React Documentation - [JavaScript in JSX with Curly Braces](https://react.dev/learn/javascript-in-jsx-with-curly-braces)

## Root Cause

JSX lets you write HTML-like markup inside a JavaScript file, commonly used in React.

Adding comments inside JSX might be tricky as JSX code is neither a plain HTML nor JavaScript.

HTML comments (`<!-- comment here -->`) are not valid syntax in JSX.

JavaScript-style comments, single or multiline, will create an additional text node in the browser, which is probably not expected.

```

<div>
  // Noncompliant: text inside node
</div>

```

To avoid that, use JavaScript multiline comments enclosed in curly braces. Single-line comments can also be used, but avoid having the ending
bracket in the same line.

```

<div>
  {
    /*
      multi-line
      comment
    */
  }
  {
    // single-line comment
  }
  { /* short form comment */ }
</div>

```

Note that JavaScript comments around attributes are also allowed (`<div /* comment */>`).

If the additional text node is intentional, prefer using a JavaScript string literal containing that comment.

```

<div>
  { '// text inside node' }
</div>

```
