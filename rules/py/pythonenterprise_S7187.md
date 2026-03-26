# PySpark Pandas DataFrame columns should not use a reserved name

**Key:** `pythonenterprise:S7187`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonenterprise

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: MEDIUM

**Tags:** `data-science`, `pyspark`

## How To Fix

To fix this issue provide a column name without leading and trailing `__`.

#### Noncompliant code example

```

import pyspark.pandas as ps

df = ps.DataFrame({'__value__': [1, 2, 3]}) # Noncompliant: __value__ is a reserved column name

```

#### Compliant solution

```

import pyspark.pandas as ps

df = ps.DataFrame({'value': [1, 2, 3]}) # Compliant

```

## Root Cause

PySpark offers powerful APIs to work with Pandas DataFrames in a distributed environment. While the integration between PySpark and Pandas is
seamless, there are some caveats that should be taken into account.

Spark Pandas API uses some special column names for internal purposes. These column names contain leading `__` and trailing
`__`. Therefore, when using PySpark with Pandas and naming or renaming columns, it is discouraged to use such reserved column names as they
are not guaranteed to yield the expected results.

## Introduction

This rule raises an issue when a PySpark Pandas DataFrame column name is set to a reserved name.

## Resources

### Documentation

  - PySpark Documentation - [Best
  Practices](https://spark.apache.org/docs/latest/api/python/tutorial/pandas_on_spark/best_practices.html#avoid-reserved-column-names)
