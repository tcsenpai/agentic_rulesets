# PySpark's "RDD.groupByKey", when used in conjunction with "RDD.mapValues" with a commutative and associative operation, should be replaced by "RDD.reduceByKey"

**Key:** `pythonenterprise:S7470`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** pythonenterprise

**Clean Code Attribute:** EFFICIENT (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `data-science`, `pyspark`

## Resources

### Documentation

  - PySpark Documentation - [pyspark.RDD.reduceByKey](https://spark.apache.org/docs/latest/api/python/reference/api/pyspark.RDD.reduceByKey.html#pyspark.RDD.reduceByKey)

  - PySpark Documentation - [pyspark.RDD.groupByKey](https://spark.apache.org/docs/latest/api/python/reference/api/pyspark.RDD.groupByKey.html#pyspark.RDD.groupByKey)

  - PySpark Documentation - [pyspark.RDD.mapValues](https://spark.apache.org/docs/latest/api/python/reference/api/pyspark.RDD.mapValues.html#pyspark.RDD.mapValues)

### Articles & blog posts

  - Spark By Example - [Spark groupByKey() vs reduceByKey()](https://sparkbyexamples.com/spark/spark-groupbykey-vs-reducebykey/)

## Introduction

This rule raises an issue when `RDD.groupByKey` is used in conjunction with `RDD.mapValues` and a commutative and associative
function instead of `RDD.reduceByKey`.

## How To Fix

To fix this issue replace the call `RDD.groupByKey` and `RDD.mapValues` with `RDD.reduceByKey`.

#### Noncompliant code example

```

from pyspark import SparkContext

sc = SparkContext("local", "Example")
rdd = sc.parallelize([("a", 1), ("b", 1), ("a", 2), ("b", 3)])
result = rdd.groupByKey().mapValues(lambda values: sum(values)).collect() # Noncompliant: an associative and commutative operation is used with `groupByKey` and `mapValues`

```

#### Compliant solution

```

from pyspark import SparkContext

sc = SparkContext("local", "Example")
rdd = sc.parallelize([("a", 1), ("b", 1), ("a", 2), ("b", 3)])
result = rdd.reduceByKey(lambda x, y: x + y).collect() # Compliant

```

## Root Cause

The PySpark API offers multiple ways of performing aggregation. When performing aggregations, data is usually shuffled between partitions. This
shuffling is needed to compute the result correctly. It has an associated cost that can impact performance, as shuffling moves data over the network
between Spark tasks.

There are however cases where some aggregation methods could be more efficient than others. For example when using `RDD.groupByKey` in
conjunction with `RDD.mapValues` if the function passed to `RDD.mapValues` is commutative and associative, it is preferable to
use `RDD.reduceByKey` instead. The performance gain from `RDD.reduceByKey` comes from the amount of data that needs to be moved
between PySpark tasks. `RDD.reduceByKey` will effectively reduce the number of rows in a partition before sending the data over the network
for further reduction. On the other hand, when using `RDD.groupByKey` with `RDD.mapValues` the reduction is only done after the
data has been moved around the cluster, effectively slowing down the computation process by transferring a higher amount of data over the network.
