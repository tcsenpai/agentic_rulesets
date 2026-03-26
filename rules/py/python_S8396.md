# Optional Pydantic fields should have explicit default values

**Key:** `python:S8396`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: HIGH
- **RELIABILITY**: HIGH

**Tags:** `pydantic`, `type-hint`, `validation`

## Introduction

This is an issue when a Pydantic model field uses `Optional[Type]` without providing an explicit default value, or when using
`Field(…​)` with `Optional[Type]` and the ellipsis operator.

## Root Cause

In Pydantic models, there is a common misconception about what `Optional[Type]` means. Many developers assume that marking a field as
`Optional[Type]` makes it optional during validation, but this is not the case.

The `Optional[Type]` type hint only indicates that a field can accept either a value of `Type` or `None`. It does
not affect whether the field is required during validation. Without an explicit default value, Pydantic will still raise a validation error if the
field is missing from the input data.

To make a field truly optional (meaning it doesn’t need to be provided during validation), you must assign a default value. This is typically
`None` for optional fields, but can be any appropriate default value.

A particularly problematic pattern is using `Field(…​)` with `Optional[Type]`. The ellipsis (`…​`) is Pydantic’s
way of explicitly marking a field as required. This creates a direct contradiction: the type hint says the field can be `None`, but
`Field(…​)` says it must be provided.

This mismatch between developer intent and actual behavior leads to unexpected validation errors in production, confusing API consumers who receive
"field required" errors for fields they reasonably expected to be optional based on the type hints.

### Exceptions

Fields typed as `Type | None`, `None | Type`, or `Union[Type, None]` are compliant, with or without a default
value.

These annotations are explicit nullable type declarations and do not imply that the field may be omitted from input data.

### What is the potential impact?

When `Optional[…​]` fields lack explicit default values, the application may reject requests where users omit fields they believe to be
optional. This leads to:

  - Poor user experience with confusing "field required" validation errors

  - API contract violations where the schema suggests fields are optional but validation requires them

  - Increased support burden as users struggle to understand why optional fields are being rejected

  - Potential data quality issues if developers work around the problem by sending placeholder values instead of omitting fields

## How To Fix

Add an explicit default value (typically `None`) to fields with `Optional` type hints. This makes the field truly optional
during validation while maintaining the type safety that allows `None` values.

For `Optional[…​]` fields, avoid the ellipsis form (`Field(…​)`) and provide an explicit default instead.

#### Noncompliant code example

```

from typing import Optional
from pydantic import BaseModel, Field

class TwitterAccount(BaseModel):
    username: str
    followers: int

class UserRead(BaseModel):
    name: str
    twitter_account: Optional[TwitterAccount]  # Noncompliant

```

#### Compliant solution

```

from typing import Optional, Union
from pydantic import BaseModel, Field

class TwitterAccount(BaseModel):
    username: str
    followers: int

class UserRead(BaseModel):
    name: str
    twitter_account: Optional[TwitterAccount] = None

```

## Resources

### Documentation

  - Pydantic - Required fields - [Official Pydantic documentation
  explaining required vs optional fields](https://docs.pydantic.dev/latest/concepts/models/#required-fields)

  - Pydantic - Field function - [Documentation on using the Field() function for field
  customization](https://docs.pydantic.dev/latest/concepts/fields/)

  - Python typing - Optional - [Python’s typing module documentation for
  Optional type hints](https://docs.python.org/3/library/typing.html#typing.Optional)
