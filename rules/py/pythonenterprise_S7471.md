# "master" and "appName" should be set when constructing PySpark "SparkContext"s and "SparkSession"s

**Key:** `pythonenterprise:S7471`
**Type:** CODE_SMELL
**Severity:** MINOR
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonenterprise

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: MEDIUM
- **MAINTAINABILITY**: MEDIUM

**Tags:** `data-science`, `pyspark`

## Introduction

This rule raises an issue when a PySpark `SparkContext` or `SparkSession` is initialized without explicitly specifying both
the `master` URL and `appName` parameters.

## Root Cause

When initializing a new `SparkContext` in PySpark, it is essential to specify both the master URL and the application name. The master
URL determines the cluster to connect to, while the application name is used to identify your application on the cluster. Since when creating a
`SparkSession` the `SparkContext` can be created implicitly, it is also important to set these parameters when creating a new
`SparkSession`.

Failing to set these parameters can lead to unexpected behavior, such as connecting to an unintended cluster or having difficulty identifying your
application in the Spark UI.

A good default for the master URL for local development is `local[*]`, which uses all available cores on your machine. Alternatively,
you can use `local[n]`, where `n` is the specific number of cores you want to allocate. However, in production environments, you
should specify the actual cluster URL (e.g., `spark://host:port` or `yarn`).

### Exceptions

When using PySpark with AWS Glue, the master and name parameters are usually not set, since AWS Glue manages these configurations automatically.
Because of this, the rule doesn’t raise if `awsglue` has been imported.

```

from pyspark.context import SparkContext
from awsglue.context import GlueContext

sc = SparkContext() # Compliant: used in the context of awsglue code
glueContext = GlueContext(sc)

```

## Resources

### Documentation

  - PySpark Documentation - [pyspark.SparkContext](https://spark.apache.org/docs/latest/api/python/reference/api/pyspark.SparkContext.html)

  - PySpark Documentation - [pyspark.SparkConf](https://spark.apache.org/docs/latest/api/python/reference/api/pyspark.SparkConf.html)

  - PySpark Documentation - [pyspark.sql.SparkSession](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.SparkSession.html)

  - Apache Spark Documentation - [Master URLs](https://spark.apache.org/docs/latest/submitting-applications.html#master-urls)

## How To Fix

To fix this issue, always provide both the `master` and `appName` parameters when creating a `SparkContext` or
`SparkSession`, either directly or through a `SparkConf` object.

#### Noncompliant code example

```

from pyspark import SparkContext

sparkContext = SparkContext() # Noncompliant: neither master nor appName are specified

sparkSession = SparkSession.builder.getOrCreate() # Noncompliant: neither master nor appName are specified

```

##### Compliant solution

```

from pyspark import SparkContext

sparkContext = SparkContext(master="local[2]", appName="MySparkApplication") # Compliant: providing both parameters explicitly

sparkSession = SparkSession.builder\
    .master("local[2]")\
    .appName("MySparkApplication")\
    .getOrCreate()

```
