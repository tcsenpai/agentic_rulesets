# The "how" parameter should be specified when joining two PySpark DataFrames

**Key:** `pythonenterprise:S7192`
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

## Resources

### Documentation

  - Spark Documentation - [DataFrame.join](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.join.html)

### Related rules

  - [S6735](/organizations/kynesyslabs/rules?open=python%3AS6735&rule_key=python%3AS6735) - When using pandas.merge or pandas.join, the parameters on, how and validate should be provided

## Root Cause

In PySpark, when joining two DataFrames, the `how` parameter specifies the type of join operation that will be performed. This parameter
is crucial because it determines how the rows from the two DataFrames are combined based on the specified join condition. Common types of join
operations include inner join, left join, right join, and outer join.

If the `how` parameter is not provided, PySpark will default to an inner join. This can lead to unexpected results if the join condition
is not met, as rows that do not satisfy the join condition will be excluded from the result.

Specifying the `how` parameter explicitly is important because it defines the logic of how you want to combine the data from the two
DataFrames. Depending on your data analysis needs, you might require different types of joins to get the desired results. For example, if you want to
include all records from one DataFrame regardless of whether they have a match in the other, you would use a left or right outer join. If you only
want records that have matches in both DataFrames, an inner join would be appropriate.

## How To Fix

To fix this issue, make sure to explicitly provide the `how` parameter when joining PySpark `DataFrames`.

#### Noncompliant code example

```

# Joining DataFrames without specifying the 'how' parameter
df1 = spark.createDataFrame([(1, 'Alice'), (2, 'Bob')], ["id", "name"])
df2 = spark.createDataFrame([(1, 'HR'), (2, 'Finance')], ["id", "department"])

# Non-compliant: 'how' parameter is not specified
joined_df = df1.join(df2, on="id")

```

#### Compliant solution

```

# Joining DataFrames with the 'how' parameter specified
df1 = spark.createDataFrame([(1, 'Alice'), (2, 'Bob')], ["id", "name"])
df2 = spark.createDataFrame([(1, 'HR'), (2, 'Finance')], ["id", "department"])

# Compliant: 'how' parameter is specified
joined_df = df1.join(df2, on="id", how="inner")

```

## Introduction

This rule raises an issue when the parameter `how` is not provided when joining two PySpark `DataFrames`.
