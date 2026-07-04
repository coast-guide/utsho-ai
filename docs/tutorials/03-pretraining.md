---
title: 03 — Pretraining locally
type: tutorial
status: draft
updated: 2026-07-04
related:
  - ./02-transformer.md
  - ./04-midtrain-and-sft.md
  - ../explanation/training-stack.md
---

# 03 — Pretraining locally

Stream a **FineWeb-Edu** subset and write the training loop by hand.

## What to build
- optimizer (**AdamW**, optionally **Muon**), cosine LR schedule, gradient accumulation
- **bf16** mixed precision, **gradient checkpointing** to survive limited VRAM
- a target model sized to fit comfortably (**~10–50M params**, pushing toward 124M with checkpointing + small
  batch) — see [scope](./00-decisions-and-scope.md)

## The VRAM wall (the lesson)
Make the memory budget explicit:

```
VRAM ≈ params×bytes + optimizer states + activations
```

This is where limited VRAM stops being abstract. It dictates model size, batch size, precision, and
checkpointing. Budget it before launching a run.

## Context
The industrial version of this loop: [The training stack](../explanation/training-stack.md).

## Related
- [The Transformer by hand](./02-transformer.md) — the model being trained.
- [Midtrain & SFT](./04-midtrain-and-sft.md) — next step.
- [The training stack](../explanation/training-stack.md) — the same loop, scaled.
