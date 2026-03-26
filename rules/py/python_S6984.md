# Einops pattern should be valid

**Key:** `python:S6984`
**Type:** BUG
**Severity:** CRITICAL
**Status:** READY
**Language:** Python
**Scope:** ALL
**Repository:** python

**Clean Code Attribute:** LOGICAL (INTENTIONAL)

## Impacts

- **RELIABILITY**: HIGH

**Tags:** `convention`, `pitfall`, `scientific-computing`

## How To Fix

Correct the syntax of the `einops` operation by balancing the parentheses and following the convention.

#### Noncompliant code example

```

from einops import rearrange
import torch

x = torch.randn(2, 3, 4, 5)
x2 = rearrange(x, 'b c h w -> b (c h w') # Noncompliant : the parentheses are not balanced

```

#### Compliant solution

```

from einops import rearrange
import torch

x = torch.randn(2, 3, 4, 5)
x2 = rearrange(x, 'b c h w -> b (c h w)')

```

## Introduction

This rule raises an issue when an incorrect pattern is provided to an `einops` operation.

## Resources

### Documentation

  - `einops` documentation - [Einops basics](https://einops.rocks/1-einops-basics/#welcome-to-einops-land)

## Root Cause

The `einops` library provides a powerful and flexible way to manipulate tensors using the Einstein summation convention. The
`einops` uses a different convention than the [traditional](https://ejenner.com/post/einsum) one. In particular, the axis names
can be more than one letter long and are separated by spaces.
