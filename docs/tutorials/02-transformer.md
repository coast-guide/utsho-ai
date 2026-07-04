---
title: 02 — The Transformer by hand
type: tutorial
status: draft
updated: 2026-07-04
related:
  - ./01-tokenizer.md
  - ./03-pretraining.md
  - ../reference/glossary.md
---

# 02 — The Transformer by hand

Write the decoder-only stack from primitives — **no `nn.Transformer`**.

## What to build
- token embedding + **RoPE** positional handling
- causal **multi-head attention**
- **MLP** block
- **RMSNorm**, residual connections, weight tying
- sampling: temperature, top-k / top-p

## Validation (the oracle)
**Overfit a single tiny batch to near-zero loss.** If it can't memorize one batch, the forward pass or the
gradients are wrong — fix that before anything else.

## Related
- [Tokenizer](./01-tokenizer.md) — produces the input token IDs.
- [Pretraining locally](./03-pretraining.md) — trains this model.
- [Glossary](../reference/glossary.md) — attention, RoPE, RMSNorm.
