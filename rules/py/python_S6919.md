# The "input_shape" parameter should not be specified for "tf.keras.Model" subclasses

**Key:** `python:S6919`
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

  - Tensorflow documentation - [Keras models](https://www.tensorflow.org/guide/intro_to_modules#keras_models)

## How To Fix

Do not specify `input_shape` in a `tf.keras.Model` subclasses

#### Noncompliant code example

```

import tensorflow as tf

class MyModel(tf.keras.Model):
    def __init__(self):
        super(MyModel, self).__init__(input_shape=...)  # Noncompliant: this parameter will be ignored

```

#### Compliant solution

```

import tensorflow as tf

class MyModel(tf.keras.Model):
    def __init__(self):
        super(MyModel, self).__init__()  # OK

```

## Introduction

This rule raises an issue when the `input_shape` is specified in a `tensorflow.keras.Model` subclass.

## Root Cause

Keras provides a full-featured model class called `tensorflow.keras.Model`. It inherits from `tensorflow.keras.layers.Layer`,
so a Keras model can be used and nested in the same way as Keras layers. Keras models come with extra functionality that makes them easy to train,
evaluate, load, save, and even train on multiple machines.

As the `tensorflow.keras.Model` class inherits from the 'tensorflow.keras.layers' you do not need to specify `input_shape` in
a subclassed model; this argument will be ignored.
