# Extra boolean casts should be removed

**Key:** `javascript:S6509`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [no-extra-boolean-cast](https://eslint.org/docs/latest/rules/no-extra-boolean-cast)

- 
MDN web docs - [Boolean
coercion](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean#boolean_coercion)

- 
MDN web docs - [Type coercion](https://developer.mozilla.org/en-US/docs/Glossary/Type_coercion)

- 
MDN web docs - [Truthy](https://developer.mozilla.org/en-US/docs/Glossary/Truthy)

- 
MDN web docs - [Falsy](https://developer.mozilla.org/en-US/docs/Glossary/Falsy)

### Articles & blog posts

- 
[Alex Devero, How Truthy and Falsy Values in JavaScript Work](https://blog.alexdevero.com/truthy-falsy-values-in-javascript/)

## Root Cause

In JavaScript, every value can be coerced into a boolean value: either `true` or `false`. Values that are coerced into
`true` are said to be [*truthy*](https://developer.mozilla.org/en-US/docs/Glossary/Truthy), and those coerced into
`false` are said to be [*falsy*](https://developer.mozilla.org/en-US/docs/Glossary/Falsy).

Explicit conversion to a boolean can be done with double negation (`!!`) or a `Boolean` call. Depending on the context, this
may be redundant as JavaScript uses implicit type coercion and automatically converts values to booleans when used with logical operators, conditional
statements, or any boolean context.

```

if (!!foo) { // Noncompliant: redundant '!!'
    // ...
}

if (Boolean(foo)) {  // Noncompliant: redundant 'Boolean' call
    // ...
}

```

A redundant boolean cast affects code readability. Not only the condition becomes more verbose but it also misleads the reader who might question
the intent behind the extra cast. The condition can be written without the Boolean cast.

```

if (foo) {
    // ...
}

```
