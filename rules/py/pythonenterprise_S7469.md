# PySpark's "DataFrame" column names should be unique

**Key:** `pythonenterprise:S7469`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonenterprise

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: HIGH
- **MAINTAINABILITY**: MEDIUM

**Tags:** `data-science`, `pyspark`

## How To Fix

To fix this issue, remove or rename the duplicate columns.

#### Noncompliant code example

```

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Example").getOrCreate()

data = [(1, "Alice", 28), (2, "Bob", 25)]
df = spark.createDataFrame(data, ["id", "name", "name"]) # Noncompliant: "name" is duplicated

```

#### Compliant solution

```

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Example").getOrCreate()

data = [(1, "Alice", 28), (2, "Bob", 25)]
df = spark.createDataFrame(data, ["id", "name", "age"]) # Compliant

```

## Root Cause

In PySpark, a `DataFrame` with duplicate column names can cause ambiguous and unexpected results with join, transformation, and data
retrieval operations, all while making the code more confusing. For example:

  - Column selection becomes unpredictable: `df.select("name")` will raise an exception

  - Joins with other DataFrames may produce unexpected results or errors

  - Saving to external data sources may fail

Case-insensitive duplicates, for example a column named "name" and "Name", are also flagged. This is because having column names that differ only
in casing creates confusion when referencing columns and makes code harder to understand and maintain leading to subtle bugs that are difficult to
detect and fix.

## Introduction

This rule raises an issue if PySpark’s data frames have duplicate column names. Both case-sensitive and case-insensitive duplicates are
considered.

## Resources

### Documentation

  - PySpark Documentation - [SparkSession.createDataFrame](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.SparkSession.createDataFrame.html)
