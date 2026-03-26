# PySpark "dropDuplicates" subset argument should not be provided with an empty list

**Key:** `pythonenterprise:S7468`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonenterprise

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: HIGH

**Tags:** `data-science`, `pyspark`

## How To Fix

To fix this issue remove the empty list or provide at least one column to the subset argument.

#### Noncompliant code example

```

from pyspark.sql import SparkSession

spark = SparkSession.builder.master("local").appName("Example").getOrCreate()

data = [("Alice", 1), ("Bob", 2), ("Alice", 1)]
df = spark.createDataFrame(data, ["name", "id"])

df.dropDuplicates([]) # Noncompliant: an empty list is provided as parameter

```

#### Compliant solution

```

from pyspark.sql import SparkSession

spark = SparkSession.builder.master("local").appName("Example").getOrCreate()

data = [("Alice", 1), ("Bob", 2), ("Alice", 1)]
df = spark.createDataFrame(data, ["name", "id"])

df.dropDuplicates(["name"]) # Compliant

```

## Resources

### Documentation

  - PySpark Documentation - [DataFrame.dropDuplicates](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.dropDuplicates.html)

  - PySpark Documentation - [DataFrame.dropDuplicatesWithinWatermark](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.dropDuplicatesWithinWatermark.html)

## Root Cause

A list of columns can be provided to the `subset` argument of PySpark’s `DataFrame.dropDuplicates` method. This will cause
the method to only consider the columns in the `subset` argument when evaluating if a row is a duplicate. It is also possible to use all
columns of the `DataFrame` by passing `None` to the `subset` argument or leaving it empty (as `None` is
the default value). However when an empty list is provided to the `subset` argument, `dropDuplicates` does not perform any
deduplication but instead removes all row except one, which can lead to unexpected results and potentially incorrect data analysis. This rule ensures
that `DataFrame.dropDuplicates` is used correctly by specifying at least one column, or not specifying a column at all.

This rule will raise issues as well on `DataFrame.drop_duplicates` and `DataFrame.dropDuplicatesWithinWatermark`.

## Introduction

This rule raises an issue when an empty list is provided to PySpark `DataFrame.dropDuplicates`, `DataFrame.drop_duplicates`
or `DataFrame.dropDuplicatesWithinWatermark`.
