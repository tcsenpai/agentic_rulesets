# Python side effects should not be used inside a "tf.function"

**Key:** `python:S6928`
**Type:** CODE_SMELL
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **RELIABILITY**: HIGH
- **MAINTAINABILITY**: MEDIUM

**Tags:** `machine-learning`, `tensorflow`

## Resources

### Documentation

  - TensorFlow Documentation - [Executing Python side
  effects](https://www.tensorflow.org/guide/function#executing_python_side_effects)

  - TensorFlow Documentation - [tf.print reference](https://www.tensorflow.org/api_docs/python/tf/print)

  - TensorFlow Documentation - [tf.summary reference](https://www.tensorflow.org/api_docs/python/tf/summary)

  - TensorFlow Documentation - [tf.Variable methods reference](https://www.tensorflow.org/api_docs/python/tf/Variable#methods)

  - TensorFlow Documentation - [tf.TensorArray reference](https://www.tensorflow.org/api_docs/python/tf/TensorArray)

  - TensorFlow Documentation - [tf.data reference](https://www.tensorflow.org/api_docs/python/tf/data)

## Root Cause

Python sides effects such as printing, mutating a list or a global variable, inside of a `tensorflow.function` may not behave as
expected. Because of the [Rules of tracing](https://www.tensorflow.org/guide/function#rules_of_tracing), the execution of side effects will
depend on the input values of the function and will execute only once per tracing.

```

import tensorflow as tf

@tf.function
def f(x):
  print("A side effect", x)

f(1) # prints "A side effect 1"
f(1) # does not print anything
f(2) # prints "A side effect 2"

```

The example above depicts the issue encountered when using Python side effects in a `tensorflow.function`. As a single trace is created
per input values, the second call to `f(1)` does not output anything to the console.

The best practice would be to avoid using Python side effects and prefer the usage of the TensorFlow API with functions such as
`tf.print` or tf.TensorArray`.

## How To Fix

To fix this issue either remove the side effect or use the corresponding TensorFlow function.

#### Noncompliant code example

```

import tensorflow as tf

@tf.function
def f(x):
  print("Printing", x) # Noncompliant print is a side effect

```

#### Compliant solution

```

import tensorflow as tf

@tf.function
def f(x):
  tf.print("Printing", x) # Compliant

```

## Introduction

This rule raises an issue when a Python side effect happens inside a `tensorflow.function`.
