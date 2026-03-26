# Object literal syntax should be used

**Key:** `javascript:S2428`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** JavaScript
**Scope:** MAIN
**Repository:** javascript

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: LOW

**Tags:** `clumsy`

## Root Cause

Object literal syntax, which initializes an object’s properties inside the object declaration is cleaner and clearer than the alternative:
creating an empty object, and then giving it properties one by one.

An issue is raised when the following pattern is met:

- 
An empty object is created.

- 
A consecutive single-line statement adds a property to the created object.

### Noncompliant code example

```

let person = {};  // Noncompliant
person.firstName = "John";
person.middleInitial = "Q";
person.lastName = "Public";

```

### Compliant solution

```

let person = {
  firstName: "John",
  middleInitial: "Q",
  lastName: "Public",
}

```
