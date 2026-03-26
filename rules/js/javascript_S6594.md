# "RegExp.exec()" should be preferred over "String.match()"

**Key:** `javascript:S6594`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `regex`, `type-dependent`

## Resources

### Documentation

- 
MDN web docs - [`String.prototype.match()`](https://developer.mozilla.org/fr/docs/Web/JavaScript/Reference/Global_Objects/String/match)

- 
MDN web docs - [`RegExp.prototype.exec()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/exec)

## Root Cause

`String.match()` behaves the same way as `RegExp.exec()` when the regular expression does not include the global flag
`g`. While they work the same, `RegExp.exec()` can be slightly faster than `String.match()`. Therefore, it should be
preferred for better performance.

The rule reports an issue on a call to `String.match()` whenever it can be replaced with semantically equivalent
`RegExp.exec()`.

```

'foo'.match(/bar/);

```

Rewrite the pattern matching from `string.match(regex)` to `regex.exec(string)`.

```

/bar/.exec('foo');

```
