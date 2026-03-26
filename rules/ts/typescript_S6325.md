# Regular expression literals should be used when possible

**Key:** `typescript:S6325`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `regex`

## Root Cause

Using regular expression literals is recommended over using the `RegExp` constructor calls if the pattern is a literal. Regular
expression literals are shorter, more readable, and do not need to be escaped like string literals. They can also be more performant because regular
expression literals are compiled only once when the script is loaded.

```

new RegExp(/foo/);
new RegExp('bar');
new RegExp('baz', 'i');
new RegExp("\\d+");
new RegExp(`qux|quuz`);

```

Using the `RegExp` constructor is suitable when the pattern is computed dynamically, for example, when the user provides it. Otherwise,
you should prefer the more concise syntax of regular expression literals.

```

/foo/;
/bar/;
/baz/i;
/\d+/;
/qux|quuz/;
new RegExp(`Dear ${title},`);

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [prefer-regex-literals](https://eslint.org/docs/latest/rules/prefer-regex-literals)

- 
MDN web docs - [Regular expressions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions)

- 
MDN web docs - [`RegExp`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp)
