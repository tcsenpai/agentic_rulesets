# AWS Lambda handlers should return only JSON serializable values

**Key:** `python:S7613`
**Type:** BUG
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: HIGH
- **MAINTAINABILITY**: LOW

## Introduction

This rule raises an issue when AWS Lambda handlers return values that are not JSON serializable.

## Root Cause

For synchronous AWS Lambda invocations, like via API Gateway or direct SDK calls, the value returned by the handler is automatically serialized
into a JSON string before being sent back in the response. If the return value contains objects that are not native JSON types like
`datetime` objects, sets, or custom class instances, the serialization will fail, causing a `TypeError`. This will prevent the
Lambda from returning a valid response to the client.

## Resources

### Documentation

  - AWS Documentation - [Define Lambda function
  handler in Python ](https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html#python-handler-return)

  - Python Documentation - [json — JSON encoder and decoder](https://docs.python.org/3/library/json.html)

  - Python Documentation - [object.__dict__
  field](https://docs.python.org/3/reference/datamodel.html#object.<em>dict</em>)

  - Python Documentation - [datetime.date.isoformat()](https://docs.python.org/3/library/datetime.html#datetime.date.isoformat)

  - Python Documentation - [dateclasses.asdict()](https://docs.python.org/3/library/dataclasses.html#dataclasses.asdict)

## How To Fix

Convert non-JSON-serializable objects to their string representation or to JSON-serializable types before returning them:

  - For `datetime` objects: Convert to ISO format strings using `.isoformat()`

  - For sets: Convert to lists using `list(set_object)`

  - For custom objects: convert them to dictionaries using the `__dict__` field, `dataclasses.asdict(…​)` for dataclasses or a
  custom `todict()` method.

See the following examples for more details on how to handle custom classes:

```

import json
import dataclasses

# A custom class representing a user
@dataclasses.dataclass
class User:
    name: str
    age: int

    def to_dict(self) -> dict:
        return { "name": self.name, "age": self.age }

user = User("Alice", 30)

# Method 1: Using __dict__ field
json.dumps(user.__dict__)

# Method 2: Using dataclasses.asdict()
json.dumps(dataclasses.asdict(user))

# Method 3: Using custom to_dict() method
json.dumps(user.to_dict())

```

#### Noncompliant code example

```

import datetime

def lambda_handler(event, context):
    return {
        "message": "Request processed successfully",
        "timestamp": datetime.datetime.now()  # Noncompliant: not JSON serializable
    }

```

#### Compliant solution

```

import datetime

def lambda_handler(event, context):
    return {
        "message": "Request processed successfully",
        "timestamp": datetime.datetime.now().isoformat()  # Compliant: converted to string
    }

```
