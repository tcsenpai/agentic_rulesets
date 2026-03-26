# "torch.tensor" should be used instead of "torch.autograd.Variable"

**Key:** `python:S6979`
**Type:** CODE_SMELL
**Severity:** MAJOR
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** CONVENTIONAL (CONSISTENT)

## Impacts

- **MAINTAINABILITY**: MEDIUM

**Tags:** `machine-learning`, `pytorch`

## Resources

### Documentation

  - Pytorch documentation - [Variable API](https://pytorch.org/docs/stable/autograd.html#variable-deprecated)

## Introduction

This rule raises when a `torch.autograd.Variable` is instantiated.

## Root Cause

The Pytorch Variable API has been deprecated. The behavior of Variables is now provided by the Pytorch tensors and can be controlled with the
`requires_grad` parameter.

The Variable API now returns tensors anyway, so there should not be any breaking changes.

## How To Fix

Replace the call to `torch.autograd.Variable` with a call to `torch.tensor` and set the `requires_grad` attribute
to `True` if needed.

#### Noncompliant code example

```

import torch

x = torch.autograd.Variable(torch.tensor([1.0]), requires_grad=True) # Noncompliant
x2 = torch.autograd.Variable(torch.tensor([1.0])) # Noncompliant

```

#### Compliant solution

```

import torch

x = torch.tensor([1.0], requires_grad=True)
x2 = torch.tensor([1.0])

```
