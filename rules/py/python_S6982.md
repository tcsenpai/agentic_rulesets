# "model.eval()" or "model.train()" should be called after loading the state of a PyTorch model

**Key:** `python:S6982`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CLEAR (INTENTIONAL)

## Impacts

- **RELIABILITY**: MEDIUM
- **MAINTAINABILITY**: LOW

**Tags:** `machine-learning`, `pytorch`

## How To Fix

Call the `torch.nn.Module.eval()` or `torch.nn.Module.train()` method on the model.

#### Noncompliant code example

```

import torch
import torchvision.models as models

model = models.vgg16()
model.load_state_dict(torch.load('model_weights.pth')) # Noncompliant: model.train() or model.eval() was not called.

```

#### Compliant solution

```

import torch
import torchvision.models as models

model = models.vgg16()
model.load_state_dict(torch.load('model_weights.pth'))
model.eval()

```

## Root Cause

When using PyTorch it is common practice to load and save a model’s state from/to a `.pth` file. Doing so allows, for example, to
instantiate an untrained model and load learned parameters coming from another pre-trained model. Once the learned parameters are loaded to the model
it is important, before inferencing, to clearly state the intention by calling `torch.nn.Module.eval()` method to set the model in
evaluation mode or calling `torch.nn.Module.train()` to indicate the training will resume. Failing to call
`torch.nn.Module.eval()` would leave the model in training mode which may not be the intention.

## Resources

### Documentation

  - PyTorch Documentation - [eval - reference](https://pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module.eval)

  - PyTorch Documentation - [train -
  reference](https://pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module.train)

  - PyTorch Documentation - [Autograd - Evaluation
  Mode](https://pytorch.org/docs/stable/notes/autograd.html#evaluation-mode-nn-module-eval)

## Introduction

This rule raises an issue when a PyTorch model state is loaded and `torch.nn.Module.eval()` or `torch.nn.Module.train()` is
not called.
