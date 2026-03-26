# Method calls should use parentheses when saving PyTorch model state

**Key:** `pythonenterprise:S7703`
**Type:** BUG
**Severity:** BLOCKER
**Status:** READY
**Language:** Python
**Scope:** MAIN
**Repository:** pythonenterprise

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **MAINTAINABILITY**: HIGH
- **RELIABILITY**: BLOCKER

**Tags:** `pytorch`

## Root Cause

When you save a PyTorch model’s state, you need to save the actual state dictionary, not a reference to the method that returns it.

In Python, `model.state_dict` without parentheses refers to the method object itself, while `model.state_dict()` with
parentheses calls the method and returns the state dictionary.

If you save the method reference, PyTorch will serialize a function object instead of the model’s parameters and buffers. When you later try to
load this saved file, PyTorch expects a dictionary but receives a function object, causing an `AttributeError: 'function' object has no attribute
'copy'`.

This error typically occurs during model loading when PyTorch tries to call `.copy()` on what it expects to be a state dictionary but is
actually a function object.

### What is the potential impact?

This issue causes runtime errors when loading saved models, leading to:

  - Application crashes during model loading

  - Failed deployments in production environments

  - Interrupted training workflows

  - Loss of training progress if the error is discovered late

#### Noncompliant code example

```

import torch
import torch.nn as nn

model = nn.Linear(10, 1)

# Saves method reference instead of state dictionary
torch.save(model.state_dict, 'model.pth')  # Noncompliant

```

#### Compliant solution

```

import torch
import torch.nn as nn

model = nn.Linear(10, 1)

# Calls method to get and save the state dictionary
torch.save(model.state_dict(), 'model.pth')

```

### Documentation

  - PyTorch Tutorials - [Saving and Loading Models](https://pytorch.org/tutorials/beginner/saving_loading_models.html)

  - PyTorch Documentation - [pytorch.save function](https://pytorch.org/docs/stable/generated/torch.save.html)

  - PyTorch Documentation - [torch.nn.Module.state_dict](https://pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.state_dict)

## Introduction

This rule raises an issue when `torch.save()` is called with a method reference instead of a method call, such as
`model.state_dict` instead of `model.state_dict()`.
