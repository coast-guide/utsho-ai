---
title: Tutorials — MOC
type: reference
status: stable
updated: 2026-07-04
related:
  - ../README.md
  - ../explanation/how-llms-are-built-and-shipped.md
---

# Tutorials (the guided build path)

Learning-oriented, in order. Each note is one phase and produces something runnable. Approach, reference
oracles, and scale: [How LLMs are built and shipped](../explanation/how-llms-are-built-and-shipped.md);
locked choices: [Decisions & scope](./00-decisions-and-scope.md).

> Machine-specific environment setup (GPU driver, CUDA/PyTorch wheels) is intentionally **not** in the wiki —
> it lives in the environment runbook for this specific machine.

## The path
0. [Decisions & scope](./00-decisions-and-scope.md) — the two locked choices; read first.
1. [Tokenizer from scratch](./01-tokenizer.md) — byte-level BPE.
2. [The Transformer by hand](./02-transformer.md) — decoder-only stack from primitives.
3. [Pretraining locally](./03-pretraining.md) — training loop, FineWeb-Edu, the VRAM wall.
4. [Midtrain & SFT](./04-midtrain-and-sft.md) — chat template + supervised fine-tuning.
5. [RL post-training](./05-rl-postraining.md) — optional GRPO on GSM8K.
6. [Ship it](./06-ship-it.md) — export, quantize, containerize, publish.
