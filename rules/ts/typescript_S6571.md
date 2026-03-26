# Type constituents of unions and intersections should not be redundant

**Key:** `typescript:S6571`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** TypeScript
**Scope:** MAIN
**Repository:** typescript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `redundant`, `type-dependent`

## Root Cause

When defining a union or intersection in TypeScript, it is possible to mistakenly include type constituents that encompass other constituents, that
don’t have any effect, or that are more restrictive. For instance,

- 
The type `something` in `any | something` is redundant because `any` covers all possible types, whatever
`something` is.

- 
The types `never` in unions like `never | something` or `unknown` in intersections like `unknown &
something` are effectless.

- 
More restrictive types in intersections like the literal type `1` in `1 & number` reduce the set of possible values to
specific ones.

Eliminating redundant types from a union or intersection type simplifies the code and enhances its readability. Moreover, it provides a clearer
representation of the actual values that a variable can hold.

## How To Fix

The redundant and overridden types should be removed.

#### Noncompliant code example

```

type UnionWithAny = any | 'redundant'; // Noncompliant
type UnionWithNever = never | 'override'; // Noncompliant
type UnionWithLiteral = number | 1; // Noncompliant

type IntersectionWithAny = any & 'redundant'; // Noncompliant
type IntersectionWithUnknown = string & unknown; // Noncompliant
type IntersectionWithLiteral = string & 'override'; // Noncompliant

```

#### Compliant solution

```

type UnionWithAny = any;
type UnionWithNever = never;
type UnionWithLiteral = number;

type IntersectionWithAny = any;
type IntersectionWithUnknown = string;
type IntersectionWithLiteral = 'override';

```

## Introduction

In unions and intersections, redundant types should not be used.

## Resources

### Documentation

- 
[typescript-eslint](https://typescript-eslint.io/) - Rule [no-redundant-type-constituents](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/docs/rules/no-redundant-type-constituents.mdx)

- 
TypeScript Documentation - [Union Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#union-types)

- 
TypeScript Documentation - [Intersection Types](https://www.typescriptlang.org/docs/handbook/2/objects.html#intersection-types)
