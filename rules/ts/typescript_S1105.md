# An open curly brace should be located at the end of a line

**Key:** `typescript:S1105`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** DEPRECATED
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** FORMATTED (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: LOW

## Introduction

This rule is deprecated, and will eventually be removed.

## Root Cause

Shared naming conventions allow teams to collaborate effectively. This rule raises an issue when the brace-style is not respecting the convention
setup in parameter:

- 
[1tbs](https://en.wikipedia.org/wiki/Indentation_style#K&R_style) (default)

- 
[allman](https://en.wikipedia.org/wiki/Indentation_style#Allman_style)

- 
[stroustrup](https://en.wikipedia.org/wiki/Indentation_style#Variant:_Stroustrup)

### Noncompliant code example

Using the parameter default (1tbs):

```

if (condition)
{                                                      //Noncompliant
  doSomething();
}                                                      //Noncompliant
else {
  doSomethingElse();
}

```

### Compliant solution

```

if (condition) {                                   //Compliant
  doSomething();
} else {                                           //Compliant
  doSomethingElse();
}

```

### Exceptions

- 
Object literals appearing as arguments can start on their own line.

```

functionWithObject(
   {                                                 //Compliant
        g: "someValue"
   }
);

```

- 
When blocks are inlined (left and right curly braces on the same line), no issue is triggered.

```

if(condition) {doSomething();}                       //Compliant

```

## Resources

### Documentation

- 
[eslint](https://eslint.org) - Rule [brace-style](https://eslint.org/docs/latest/rules/brace-style)

## Parameters

### `braceStyle`
enforced brace-style: 1tbs, stroustrup or allman.
- **Type:** STRING
- **Default:** `1tbs`
