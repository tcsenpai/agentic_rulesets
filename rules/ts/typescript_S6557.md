# Ends of strings should be checked with "startsWith()" and "endsWith()"

**Key:** `typescript:S6557`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `es2015`, `type-dependent`

## How To Fix

One should use `String#startsWith` to check the start of a string and `String#endsWith` to check the end.

#### Noncompliant code example

```

const str = 'abc';

str[0] === 'a';
str.charAt(0) === 'a';
str.indexOf('abc') === 0;
str.slice(0, 3) === 'abc';
str.substring(0, 3) === 'abc';
str.match(/^abc/) != null;
/^abc/.test(str);

```

#### Compliant solution

```

str.startsWith('abc');

```

#### Noncompliant code example

```

const str = 'abc';

str[str.length - 1] === 'c';
str.charAt(str.length - 1) === 'c';
str.lastIndexOf('abc') === str.length - 3;
str.slice(-3) === 'abc';
str.substring(str.length - 3) === 'abc';
str.match(/abc$/) != null;
/abc$/.test(str);

```

#### Compliant solution

```

str.endsWith('abc');

```

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [prefer-string-starts-ends-with](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/prefer-string-starts-ends-with.mdx)

- 
MDN web docs - [String#startsWith](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/startsWith)

- 
MDN web docs - [String#endsWith](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/endsWith)

## Root Cause

When writing code, it is quite common to test patterns against string ends. For a long time, JavaScript did not provide proper support for this use
case. As a result, developers have been relying on various programming subtleties to check the start or end of a string. Examples are getting the
index of a substring, slicing the beginning of a string, extracting a substring from the head, matching a regular expression beginning or ending with
a pattern, and so on.

While these approaches are all technically valid, they look more like hacking than anything else, blur the developer’s intent, but more
importantly affect code readability.

Since ES2015, JavaScript provides `String#startsWith` and `String#endsWith`, which are the preferred ways to test patterns
against string ends.
