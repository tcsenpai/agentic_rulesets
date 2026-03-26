# The "validate_indices" argument should not be set for "tf.gather" function call

**Key:** `python:S6925`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: MEDIUM
- **MAINTAINABILITY**: MEDIUM

**Tags:** `machine-learning`, `tensorflow`

## Resources

### Documentation

  - Tensorflow documentation - [tf.gather](https://www.tensorflow.org/api_docs/python/tf/gather)

## How To Fix

#### Noncompliant code example

```

import tensorflow as tf

x = tf.constant([[1, 2], [3, 4]])
y = tf.gather(x, [1], validate_indices=True)  # Noncompliant: validate_indices is deprecated

```

#### Compliant solution

```

import tensorflow as tf

x = tf.constant([[1, 2], [3, 4]])
y = tf.gather(x, [1])  # OK

```

## Root Cause

The `tf.gather` function allows you to gather slices from a tensor along a specified axis according to the indices provided. The
`validate_indices` argument is deprecated and setting its value has no effect. Indices are always validated on CPU and never validated on
GPU.

## Introduction

This rule raises an issue when the `validate_indices` argument is set for `tf.gather ` function call.
