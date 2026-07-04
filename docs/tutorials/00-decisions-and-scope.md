---
title: 00 — Decisions and scope
type: tutorial
status: stable
updated: 2026-07-04
related:
  - ../explanation/how-llms-are-built-and-shipped.md
  - ./01-tokenizer.md
---

# 00 — Decisions and scope

Two choices are locked; everything downstream assumes them.

## 1. Abstraction level: PyTorch tensors + autograd

Every layer, the attention mechanism, the training loop, the tokenizer, and inference are **written by
hand**. Autograd computes gradients; CUDA does the arithmetic. Nothing about the architecture is hidden, but
we do not re-derive backprop by hand or write custom kernels. This is the nanoGPT/nanochat altitude — fully
legible, and fast enough to run on a consumer GPU.

## 2. Compute: laptop-only, keep the model small

All development, debugging, and the "real" runs stay on a single small consumer GPU. Model size is capped to
fit limited VRAM — roughly **10M–50M parameters**, pushing toward GPT-2-124M with memory tricks. The code is
written so the *same* training script could later run on a rented multi-GPU node by config change only, but
that is out of scope for now. Rationale and numbers: [Scale reality](../explanation/how-llms-are-built-and-shipped.md#scale-reality-why-this-project-keeps-the-model-small).

## Consequence

The [VRAM wall](./03-pretraining.md) is a hard design constraint, not an afterthought — it dictates model
size, batch size, precision, and checkpointing from the start.

## Related
- [How LLMs are built and shipped](../explanation/how-llms-are-built-and-shipped.md) — the surrounding picture.
- [Tokenizer](./01-tokenizer.md) — next step.
