# Collection sizes and array length comparisons should make sense

**Key:** `python:S3981`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `confusing`

## Root Cause

The length of a collection is always greater than or equal to zero. Testing it doesn’t make sense, since the result is always
`true`.

```

mylist = []
if len(myList) >= 0:  # Noncompliant: always true
    pass

```

Similarly testing that it is less than zero will always return `false`.

```

if len(myList) < 0:  # Noncompliant: always false
    pass
----

```

Fix the code to properly check for emptiness if it was the intent, or remove the redundant code to keep the current behavior.
